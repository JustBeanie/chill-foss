#!/usr/bin/env python3
"""Report evidence and project URLs that no longer resolve. Informational only."""
from __future__ import annotations

import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

DATA = Path(__file__).resolve().parent.parent / "data" / "projects.yaml"
UA = "chill-foss-linkcheck/1.0"


def status(url: str) -> tuple[str, str]:
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return url, str(r.status)
        except urllib.error.HTTPError as exc:
            if method == "HEAD" and exc.code in (403, 405, 429, 501):
                continue
            return url, str(exc.code)
        except Exception as exc:  # noqa: BLE001 - report anything
            return url, type(exc).__name__
    return url, "unknown"


def main() -> int:
    data = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    urls = set()
    for p in data["projects"]:
        urls.update(u for u in (p.get("url"), p.get("repo")) if u)
        urls.update(e["url"] for e in p.get("evidence", []))
    with ThreadPoolExecutor(8) as pool:
        results = sorted(pool.map(status, sorted(urls)))
    bad = [(u, s) for u, s in results if not s.startswith(("2", "3"))]
    for u, s in bad:
        print(f"{s}\t{u}")
    print(f"{len(urls) - len(bad)}/{len(urls)} URLs ok")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
