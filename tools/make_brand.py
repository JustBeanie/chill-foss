#!/usr/bin/env python3
"""Regenerate the chill-foss brand assets: tag badges, adopter badges, and the README banner.

The logo (brand/logo.svg) is hand-drawn; everything else is generated from it and the palette
below. Run after changing a label, color, or the logo.
"""
from __future__ import annotations

import re
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
BADGES = ROOT / "badges"
BRAND = ROOT / "brand"

# Palette (also documented in brand/BRAND.md)
MOSS = "#2F4A3A"
SAGE = "#6B8F71"
CREAM = "#F4EFE6"
WATER = "#9CC5C9"

# tag -> (label, value, color)
TAG_BADGES = {
    "ai-policy-permissive": ("AI policy", "chill", SAGE),
    "ai-features": ("AI", "features", "#4F8A8B"),
    "ai-tooling": ("AI", "tooling", "#5B7DB1"),
    "llm-friendly-docs": ("LLM", "friendly docs", "#7A6FA8"),
    "bans-ai": ("AI", "banned", "#C0634A"),
    "vague-ai-policy": ("AI policy", "vague", "#A07A45"),
    "state-funded": ("funding", "state", "#D9A441"),
    "funding-influenced": ("funding", "influenced", "#B5573B"),
    "political-statement": ("politics", "in repo", "#8E6C8A"),
    "hostile-maintainers": ("maintainers", "hostile", "#8B3A52"),
    "readded": ("listing", "readded", "#A56565"),
    "high-cortisol": ("cortisol", "high", "#2B2B2B"),
    "funding-open": ("funding", "open", "#3E7F8C"),
    "funding-limited": ("funding", "limited", "#7A5C99"),
    "funding-none": ("funding", "none found", "#8A8A8A"),
}
# badges other projects can put in their own README
ADOPTER_BADGES = {
    "low-cortisol": ("cortisol", "low", SAGE),
    "chill-listed": ("chill-foss", "listed", "#4F8A8B"),
    "license-cc0": ("license", "CC0", SAGE),
}

LEAF = (
    '<path d="M7 14 C6 9 9 5.5 15 5 C15.5 10.5 12 14 7 14 Z" fill="{fill}"/>'
    '<path d="M7.5 13.5 L13 8" stroke="{stroke}" stroke-width="1.1" stroke-linecap="round"/>'
)


def text_width(text: str) -> int:
    # Verdana 11px averages about 6.8px per character; good enough for short labels.
    return round(len(text) * 6.8)


def luminance(hex_colour: str) -> float:
    r, g, b = (int(hex_colour[i : i + 2], 16) / 255 for i in (1, 3, 5))
    lin = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def badge(label: str, value: str, color: str) -> str:
    icon_w = 18
    lw = icon_w + text_width(label) + 10
    rw = text_width(value) + 16
    w, h = lw + rw, 20
    value_fill = MOSS if luminance(color) > 0.35 else "#FFFFFF"
    aria = escape(f"{label}: {value}")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{aria}">
<title>{aria}</title>
<clipPath id="p"><rect width="{w}" height="{h}" rx="10"/></clipPath>
<g clip-path="url(#p)">
<rect width="{lw}" height="{h}" fill="{MOSS}"/>
<rect x="{lw}" width="{rw}" height="{h}" fill="{color}"/>
</g>
{LEAF.format(fill=SAGE if color != SAGE else "#9FC2A4", stroke=MOSS)}
<g font-family="Verdana,DejaVu Sans,sans-serif" font-size="11" text-anchor="middle">
<text x="{icon_w + (lw - icon_w) / 2 - 2}" y="14" fill="{CREAM}">{escape(label)}</text>
<text x="{lw + rw / 2}" y="14" fill="{value_fill}" font-weight="bold">{escape(value)}</text>
</g>
</svg>
"""


def logo_inner() -> str:
    svg = (BRAND / "logo.svg").read_text(encoding="utf-8")
    body = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1)
    body = re.sub(r"<title>.*?</title>", "", body, flags=re.S)
    return body.replace('id="disc"', 'id="logo-disc"').replace("url(#disc)", "url(#logo-disc)")


def banner() -> str:
    w, h = 880, 220
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="chill-foss: FOSS that won't raise your cortisol">
<title>chill-foss</title>
<rect width="{w}" height="{h}" rx="24" fill="{CREAM}"/>
<path d="M0 {h - 34} Q110 {h - 46} 220 {h - 34} T440 {h - 34} T660 {h - 34} T880 {h - 34} L880 {h - 24} Q880 {h} 856 {h} L24 {h} Q0 {h} 0 {h - 24} Z" fill="{WATER}" opacity="0.55"/>
<g transform="translate(36 30) scale(1)">{logo_inner()}</g>
<g font-family="Trebuchet MS,Segoe UI,Helvetica,Arial,sans-serif">
<text x="230" y="112" font-size="68" font-weight="bold" fill="{MOSS}">chill-foss</text>
<text x="234" y="152" font-size="24" fill="{SAGE}">FOSS that won't raise your cortisol.</text>
</g>
</svg>
"""


def chill_button() -> str:
    """A 545x153 button shaped like the Buy Me a Coffee button, with Mellow, for project READMEs."""
    w, h = 545, 153
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Keep it chill: the Low-Cortisol Project Standard">
<title>Keep it chill</title>
<rect width="{w}" height="{h}" rx="16" fill="{SAGE}"/>
<g transform="translate(22 14) scale(0.78)">{logo_inner()}</g>
<text x="166" y="98" font-family="Trebuchet MS,Segoe UI,Helvetica,Arial,sans-serif" font-size="58" font-weight="bold" fill="{CREAM}">Keep it chill</text>
</svg>
"""


def main() -> None:
    BADGES.mkdir(exist_ok=True)
    for name, spec in {**TAG_BADGES, **ADOPTER_BADGES}.items():
        (BADGES / f"{name}.svg").write_text(badge(*spec), encoding="utf-8", newline="\n")
    (BRAND / "banner.svg").write_text(banner(), encoding="utf-8", newline="\n")
    (BRAND / "chill-button.svg").write_text(chill_button(), encoding="utf-8", newline="\n")
    print(f"wrote {len(TAG_BADGES) + len(ADOPTER_BADGES)} badges, brand/banner.svg and brand/chill-button.svg")


if __name__ == "__main__":
    main()
