#!/usr/bin/env python3
"""Regenerate the flat SVG badges in badges/. Run after changing a label or colour."""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "badges"
BADGES = {
    "ai-policy-permissive": ("AI policy", "permissive", "#2e7d32"),
    "ai-features": ("AI", "features", "#1565c0"),
    "ai-tooling": ("AI", "tooling", "#00838f"),
    "llm-friendly-docs": ("LLM", "friendly docs", "#6a1b9a"),
    "bans-ai": ("AI", "banned", "#b71c1c"),
    "state-funded": ("funding", "state", "#e65100"),
    "political-statement": ("politics", "in repo", "#4e342e"),
    "high-cortisol": ("cortisol", "high", "#000000"),
    "hostile-maintainers": ("maintainers", "hostile", "#880e4f"),
}
LEFT = "#555"


def width(text: str) -> int:
    return int(len(text) * 6.6) + 12


def svg(left: str, right: str, colour: str) -> str:
    lw, rw = width(left), width(right)
    w = lw + rw
    label = escape(f"{left}: {right}")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="20" role="img" aria-label="{label}">
<title>{label}</title>
<clipPath id="r"><rect width="{w}" height="20" rx="3"/></clipPath>
<g clip-path="url(#r)"><rect width="{lw}" height="20" fill="{LEFT}"/><rect x="{lw}" width="{rw}" height="20" fill="{colour}"/></g>
<g fill="#fff" text-anchor="middle" font-family="Verdana,DejaVu Sans,sans-serif" font-size="11">
<text x="{lw / 2}" y="14">{escape(left)}</text><text x="{lw + rw / 2}" y="14">{escape(right)}</text>
</g>
</svg>
"""


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for tag, (left, right, colour) in BADGES.items():
        (OUT / f"{tag}.svg").write_text(svg(left, right, colour), encoding="utf-8", newline="\n")
    print(f"wrote {len(BADGES)} badges")


if __name__ == "__main__":
    main()
