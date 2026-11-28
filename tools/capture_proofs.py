#!/usr/bin/env python3
"""Capture public proof for evidence links: excerpt, page hash, Wayback snapshot, screenshots.

Writes to a checkout of chill-foss-proofs:
    proofs/<project-slug>/<tag>-<n>/{excerpt.md, page.png, card.png, meta.json}
and records `archive:` (Wayback URL) and `proof:` (folder URL) on each evidence item in
data/projects.yaml.

usage:
    python tools/capture_proofs.py --proofs ../chill-foss-proofs [--flags-only] [--limit N]
                                   [--no-wayback] [--no-screens] [--page-screens] [--name PROJECT]

Needs Microsoft Edge or Chrome for screenshots (headless). Evidence cards are
captured by default. Review every optional page screenshot for contact details
and unrelated material before publishing it. Re-running skips captured items.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "projects.yaml"
sys.path.insert(0, str(ROOT / "tools"))
from build_readme import FLAGS  # noqa: E402

PROOFS_WEB = "https://github.com/JustBeanie/chill-foss-proofs/tree/main/proofs"
UA = "Mozilla/5.0 (compatible; chill-foss-proofs/1.0; +https://github.com/JustBeanie/chill-foss)"
BROWSERS = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            "msedge", "google-chrome", "chromium", "chromium-browser"]
WAYBACK_PAUSE = 12  # seconds between Save Page Now requests


def slugify(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def raw_url(url: str) -> str:
    """Best URL for the source text (raw files, commit patches)."""
    u = url.split("#", 1)[0]
    m = re.match(r"https://github\.com/([^/]+/[^/]+)/blob/([^/]+)/(.+)", u)
    if m:
        return f"https://raw.githubusercontent.com/{m.group(1)}/{m.group(2)}/{m.group(3)}"
    m = re.match(r"https://github\.com/([^/]+/[^/]+)/commit/([0-9a-f]+)", u)
    if m:
        return f"https://github.com/{m.group(1)}/commit/{m.group(2)}.patch"
    if "/-/blob/" in u:
        return u.replace("/-/blob/", "/-/raw/")
    if "codeberg.org" in u and "/src/branch/" in u:
        return u.replace("/src/branch/", "/raw/branch/")
    return u


def fetch(url: str) -> tuple[int, bytes]:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read() or b""
    except Exception:
        return 0, b""


def pdf_text(body: bytes) -> str:
    """Extract text from a PDF with pdftotext (poppler); empty if it isn't installed."""
    exe = shutil.which("pdftotext")
    if not exe:
        return ""
    with tempfile.TemporaryDirectory() as d:
        src = Path(d) / "source.pdf"
        src.write_bytes(body)
        r = subprocess.run([exe, "-layout", "-enc", "UTF-8", str(src), "-"], capture_output=True, timeout=120)
        return r.stdout.decode("utf-8", "ignore") if r.returncode == 0 else ""


def to_text(body: bytes) -> str:
    if body[:5] == b"%PDF-":
        return re.sub(r"[ \t]+", " ", pdf_text(body))
    t = body.decode("utf-8", "ignore")
    if "<html" in t[:2000].lower() or "<!doctype" in t[:200].lower():
        t = re.sub(r"(?is)<(script|style|nav|header|footer)[^>]*>.*?</\1>", " ", t)
        t = re.sub(r"(?i)</(p|div|li|h\d|tr|br)>|<br\s*/?>", "\n", t)
        t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"[ \t]+", " ", t)


def excerpt(text: str, note: str, tag: str) -> str:
    words = {w.lower() for w in re.findall(r"[A-Za-z][A-Za-z'-]{3,}", note)} - {
        "with", "that", "this", "from", "their", "have", "ships", "merged", "commit", "project"}
    if tag == "ai-tooling":
        lines = [l for l in text.splitlines() if re.search(r"(?i)^(subject|co-authored-by|assisted-by|from):", l.strip())]
        if lines:
            return "\n".join(l.strip() for l in lines[:6])[:600]
    paras = [p.strip() for p in re.split(r"\n\s*\n|(?<=\.)\s{2,}", text) if len(p.strip()) > 30]
    if not paras:
        return text.strip()[:500]
    def score(i: int) -> float:
        p = paras[i].lower()
        return (sum(w in p for w in words) + 0.5 * bool(re.search(r"\bai\b|llm|generative|language model", p))
                + 0.001 * min(len(p), 400) - 0.5 * p.lstrip().startswith("#"))

    i = max(range(len(paras)), key=score)
    best = paras[i]
    if (len(best) < 160 or best.lstrip().startswith("#")) and i + 1 < len(paras):
        best = best + "\n" + paras[i + 1]  # headings and short lines: include what follows
    best = re.sub(r"[ \t]*\n[ \t]*", "\n", best).strip()
    return best if len(best) <= 600 else best[:599].rsplit(" ", 1)[0] + "…"


EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def redact(text: str) -> str:
    """Proofs are about projects, not people: never republish personal contact details."""
    return EMAIL_RE.sub("[email removed]", text)


def wayback(url: str) -> str | None:
    save = "https://web.archive.org/save/" + url
    req = urllib.request.Request(save, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            loc = r.headers.get("Content-Location") or r.geturl()
    except Exception:
        loc = None
    if loc and "/web/" in loc:
        return loc if loc.startswith("http") else "https://web.archive.org" + loc
    st, body = fetch("https://archive.org/wayback/available?url=" + urllib.parse.quote(url, safe=""))
    try:
        snap = json.loads(body)["archived_snapshots"]["closest"]
        return snap["url"].replace("http://", "https://") if snap.get("available") else None
    except Exception:
        return None


def browser() -> str | None:
    for b in BROWSERS:
        if Path(b).exists() or shutil.which(b):
            return b if Path(b).exists() else shutil.which(b)
    return None


def shot(url: str, out: Path, height: int = 4000) -> bool:
    b = browser()
    if not b:
        return False
    subprocess.run([b, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size=1280,{height}",
                    "--virtual-time-budget=10000", f"--screenshot={out.resolve()}", url],
                   capture_output=True, timeout=120)
    return out.exists() and out.stat().st_size > 2000


def card(project: str, tag: str, url: str, quote: str, fetched: str, digest: str, out: Path) -> bool:
    page = f"""<!doctype html><meta charset="utf-8"><style>
body{{margin:0;background:#F4EFE6;font:16px/1.5 'Segoe UI',Helvetica,Arial,sans-serif;color:#2F4A3A}}
.c{{margin:28px;padding:28px 32px;background:#fff;border-radius:18px;border:3px solid #6B8F71}}
h1{{font-size:22px;margin:0 0 4px}} .t{{color:#6B8F71;font-weight:600;margin-bottom:16px}}
blockquote{{margin:0;padding:14px 18px;background:#FFF6C9;border-left:6px solid #D9A441;border-radius:8px;font-size:18px;white-space:pre-wrap}}
.m{{margin-top:16px;font-size:13px;color:#555;word-break:break-all}}</style>
<div class="c"><h1>{html.escape(project)}</h1><div class="t">{html.escape(tag)}</div>
<blockquote>{html.escape(quote)}</blockquote>
<div class="m">Source: {html.escape(url)}<br>Fetched: {fetched} UTC<br>SHA-256 of fetched source: {digest}</div></div>"""
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(page)
    try:
        # roughly 70 characters per wrapped line at 1280px; leave room for the header and footer
        lines = sum(max(1, -(-len(l) // 70)) for l in quote.splitlines()) or 1
        return shot(Path(f.name).as_uri(), out, height=min(2400, 300 + 38 * lines))
    finally:
        Path(f.name).unlink(missing_ok=True)


def record(text: str, name: str, url: str, tag: str, archive: str | None, proof: str) -> str:
    """Add archive:/proof: lines to the matching evidence item in projects.yaml text."""
    m = re.search(rf"(?m)^  - name: \"?{re.escape(name)}\"?\n", text)
    if not m:
        return text
    nxt = re.search(r"(?m)^  - name: ", text[m.end():])
    end = m.end() + nxt.start() if nxt else len(text)
    block = text[m.start():end]
    em = re.search(rf"(?m)^      - tag: {re.escape(tag)}\n        url: {re.escape(url)}\n((?:        .*\n)*)", block)
    if not em:
        return text
    body = em.group(1)
    body = re.sub(r"(?m)^        (archive|proof): .*\n", "", body)
    add = (f"        archive: {archive}\n" if archive else "") + f"        proof: {proof}\n"
    block = block[:em.start(1)] + body + add + block[em.end(1):]
    return text[:m.start()] + block + text[end:]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--proofs", required=True, type=Path)
    ap.add_argument("--flags-only", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--no-wayback", action="store_true")
    screens = ap.add_mutually_exclusive_group()
    screens.add_argument("--no-screens", action="store_true")
    screens.add_argument("--page-screens", action="store_true",
                         help="also capture page screenshots for manual review before publishing")
    ap.add_argument("--name")
    ap.add_argument("--cards-only", action="store_true",
                    help="re-render card.png for existing captures from their saved excerpt and metadata")
    ap.add_argument("--apply", action="store_true",
                    help="only record archive:/proof: from existing captures into data/projects.yaml")
    a = ap.parse_args()

    if a.cards_only:
        n_cards = 0
        for meta_path in sorted((a.proofs / "proofs").glob("*/*/meta.json")):
            m = json.loads(meta_path.read_text(encoding="utf-8"))
            ex = (meta_path.parent / "excerpt.md").read_text(encoding="utf-8")
            quote = "\n".join(l[2:] for l in ex.splitlines() if l.startswith("> "))
            if card(m["project"], m["tag"], m["url"], quote, m["fetched_utc"], m["sha256"], meta_path.parent / "card.png"):
                n_cards += 1
        print(f"re-rendered {n_cards} cards")
        return 0

    if a.apply:
        text = DATA.read_text(encoding="utf-8")
        n_rec = 0
        for meta_path in sorted((a.proofs / "proofs").glob("*/*/meta.json")):
            m = json.loads(meta_path.read_text(encoding="utf-8"))
            proof = f"{PROOFS_WEB}/{meta_path.parent.parent.name}/{meta_path.parent.name}"
            new = record(text, m["project"], m["url"], m["tag"], m.get("wayback"), proof)
            n_rec += new != text
            text = new
        yaml.safe_load(text)
        DATA.write_text(text, encoding="utf-8", newline="\n")
        print(f"recorded {n_rec} proofs in {DATA.name}")
        return 0

    projects = yaml.safe_load(DATA.read_text(encoding="utf-8"))["projects"]
    items = []
    for p in projects:
        if a.name and p["name"] != a.name:
            continue
        counter: dict[str, int] = {}
        for e in p["evidence"]:
            counter[e["tag"]] = counter.get(e["tag"], 0) + 1
            if a.flags_only and e["tag"] not in FLAGS:
                continue
            items.append((p["name"], e, counter[e["tag"]]))
    items.sort(key=lambda x: x[1]["tag"] not in FLAGS)  # flags first

    done = 0
    for name, e, n in items:
        folder = a.proofs / "proofs" / slugify(name) / f"{e['tag']}-{n}"
        meta_path = folder / "meta.json"
        if meta_path.exists() and json.loads(meta_path.read_text(encoding="utf-8")).get("url") == e["url"]:
            continue
        fetched = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M")
        status, body = fetch(raw_url(e["url"]))
        text = to_text(body) if body else ""
        if not 200 <= status < 300 or not text.strip():
            print(f"Could not capture {name} ({e['tag']}): HTTP {status}", file=sys.stderr)
            continue
        folder.mkdir(parents=True, exist_ok=True)
        digest = hashlib.sha256(body).hexdigest()
        raw_quote = excerpt(text, e["note"], e["tag"])
        quote = redact(raw_quote)
        note = redact(e["note"])
        personal = quote != raw_quote or note != e["note"]
        archive = None if a.no_wayback else wayback(e["url"])
        shots = []
        page_path = folder / "page.png"
        page_path.unlink(missing_ok=True)
        if not a.no_screens:
            if a.page_screens and not personal and shot(e["url"], page_path):
                shots.append("page.png")
            if card(name, e["tag"], e["url"], quote, fetched, digest, folder / "card.png"):
                shots.append("card.png")
        (folder / "excerpt.md").write_text(
            f"# {name}: `{e['tag']}`\n\n" + "\n".join("> " + l for l in quote.splitlines()) +
            f"\n\nSource: <{e['url']}>  \nFetched: {fetched} UTC  \nArchived: {archive or 'not available'}\n",
            encoding="utf-8", newline="\n")
        meta_path.write_text(json.dumps({
            "project": name, "tag": e["tag"], "url": e["url"], "fetched_from": raw_url(e["url"]),
            "http_status": status, "fetched_utc": fetched, "sha256": digest, "bytes": len(body),
            "wayback": archive, "screenshots": shots, "note": note,
            "redacted": "personal contact details removed; page screenshot skipped" if personal else None}, indent=2), encoding="utf-8", newline="\n")
        done += 1
        print(f"[{done}] {name} {e['tag']}-{n} http={status} wayback={'yes' if archive else 'no'} shots={len(shots)}", flush=True)
        if a.limit and done >= a.limit:
            break
        if archive and not a.no_wayback:
            time.sleep(WAYBACK_PAUSE)
    print(f"captured {done}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
