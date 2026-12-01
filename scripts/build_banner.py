#!/usr/bin/env python3
"""Generate minimal light and dark GitHub profile header banners.

Zero third-party dependencies (Python 3.10+ stdlib only), deterministic output.

Usage:
    python3 scripts/build_banner.py
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

MONO_FONT = (
    "'JetBrains Mono','Fira Code',ui-monospace,SFMono-Regular,"
    "Menlo,Consolas,'DejaVu Sans Mono','Liberation Mono',monospace"
)
SANS_FONT = (
    "-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Helvetica,Arial,sans-serif"
)

THEMES = {
    "dark": {
        "bg_start": "#11161d",
        "bg_end": "#0d1117",
        "border": "#30363d",
        "grid": "#21262d",
        "node_fill": "#161b22",
        "node_stroke": "#30363d",
        "node_rule": "#21262d",
        "bar_hi": "#484f58",
        "bar_lo": "#30363d",
        "connector": "#30363d",
        "dot": "#484f58",
        "fg": "#e6edf3",
        "at": "#6e7681",
        "sub": "#8b949e",
        "meta": "#6e7681",
        "accent": "#3fb950",
    },
    "light": {
        "bg_start": "#ffffff",
        "bg_end": "#f6f8fa",
        "border": "#d0d7de",
        "grid": "#e6ebf1",
        "node_fill": "#ffffff",
        "node_stroke": "#d0d7de",
        "node_rule": "#eaeef2",
        "bar_hi": "#afb8c1",
        "bar_lo": "#d0d7de",
        "connector": "#afb8c1",
        "dot": "#8c959f",
        "fg": "#1f2328",
        "at": "#8c959f",
        "sub": "#57606a",
        "meta": "#6e7781",
        "accent": "#1a7f37",
    },
}


def build_banner_svg(theme_name: str) -> str:
    """Build a crisp 860x168 minimal banner SVG for the requested theme."""
    t = THEMES[theme_name]
    w, h = 860, 168

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="bt">
  <title id="bt">@AxD99999 — Full-stack web, backend, and data systems</title>
  <style>
    .handle {{ font-family: {MONO_FONT}; font-size: 24px; font-weight: 700; letter-spacing: -0.02em; }}
    .sub {{ font-family: {SANS_FONT}; font-size: 14.5px; font-weight: 400; fill: {t['sub']}; }}
    .meta {{ font-family: {MONO_FONT}; font-size: 11.5px; font-weight: 500; fill: {t['meta']}; white-space: pre; }}
  </style>
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{t['bg_start']}"/>
      <stop offset="100%" stop-color="{t['bg_end']}"/>
    </linearGradient>
    <linearGradient id="fadeGrad" x1="480" y1="0" x2="680" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="1"/>
    </linearGradient>
    <mask id="gridFade">
      <rect x="480" y="0" width="380" height="{h}" fill="url(#fadeGrad)"/>
    </mask>
    <pattern id="dotGrid" width="16" height="16" patternUnits="userSpaceOnUse">
      <circle cx="8" cy="8" r="1" fill="{t['grid']}"/>
    </pattern>
    <clipPath id="cardClip">
      <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="10"/>
    </clipPath>
  </defs>
  <g clip-path="url(#cardClip)">
    <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="10" fill="url(#bgGrad)"/>

    <!-- Subtle right-hand dot matrix -->
    <rect x="480" y="1" width="379" height="{h - 2}" fill="url(#dotGrid)" mask="url(#gridFade)"/>

    <!-- Architectural 3-node topology motif -->
    <g fill="none">
      <path d="M 682,53 L 702,53 L 702,74 L 722,74" stroke="{t['connector']}" stroke-width="1"/>
      <path d="M 682,115 L 702,115 L 702,94 L 722,94" stroke="{t['connector']}" stroke-width="1"/>
    </g>

    <!-- Top-left node -->
    <rect x="590" y="34" width="92" height="38" rx="6" fill="{t['node_fill']}" stroke="{t['node_stroke']}" stroke-width="1"/>
    <line x1="590" y1="46" x2="682" y2="46" stroke="{t['node_rule']}" stroke-width="1"/>
    <rect x="599" y="53" width="36" height="3" rx="1.5" fill="{t['bar_hi']}"/>
    <rect x="599" y="60" width="54" height="3" rx="1.5" fill="{t['bar_lo']}"/>

    <!-- Bottom-left node -->
    <rect x="590" y="96" width="92" height="38" rx="6" fill="{t['node_fill']}" stroke="{t['node_stroke']}" stroke-width="1"/>
    <line x1="590" y1="108" x2="682" y2="108" stroke="{t['node_rule']}" stroke-width="1"/>
    <rect x="599" y="115" width="44" height="3" rx="1.5" fill="{t['bar_hi']}"/>
    <rect x="599" y="122" width="60" height="3" rx="1.5" fill="{t['bar_lo']}"/>

    <!-- Right core node -->
    <rect x="722" y="54" width="96" height="60" rx="6" fill="{t['node_fill']}" stroke="{t['node_stroke']}" stroke-width="1"/>
    <line x1="722" y1="72" x2="818" y2="72" stroke="{t['node_rule']}" stroke-width="1"/>
    <circle cx="733" cy="63" r="2.5" fill="{t['accent']}"/>
    <rect x="741" y="61.5" width="34" height="3" rx="1.5" fill="{t['bar_lo']}"/>
    <rect x="731" y="81" width="52" height="3" rx="1.5" fill="{t['bar_hi']}"/>
    <rect x="731" y="90" width="68" height="3" rx="1.5" fill="{t['bar_lo']}"/>
    <rect x="731" y="99" width="42" height="3" rx="1.5" fill="{t['bar_lo']}"/>

    <!-- Junction dots -->
    <circle cx="682" cy="53" r="2" fill="{t['dot']}"/>
    <circle cx="682" cy="115" r="2" fill="{t['dot']}"/>
    <circle cx="722" cy="74" r="2" fill="{t['dot']}"/>
    <circle cx="722" cy="94" r="2" fill="{t['dot']}"/>

    <!-- Left typography -->
    <text x="40" y="66" class="handle"><tspan fill="{t['at']}">@</tspan><tspan fill="{t['fg']}">AxD99999</tspan></text>
    <text x="40" y="96" class="sub">Full-stack web, backend, and data systems</text>
    <circle cx="44" cy="124" r="3" fill="{t['accent']}"/>
    <text x="56" y="128" class="meta">C# / .NET · TypeScript · React / Next.js · Node.js · SQL · Docker</text>
  </g>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="10" fill="none" stroke="{t['border']}" stroke-width="1"/>
</svg>
"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for theme_name in THEMES:
        out_path = ASSETS / f"banner-{theme_name}.svg"
        out_path.write_text(build_banner_svg(theme_name), encoding="utf-8")
        print(f"wrote {out_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
