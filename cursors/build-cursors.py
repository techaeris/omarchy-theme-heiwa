#!/usr/bin/env python3
"""Build the Heiwa-Hinoki XCursor (24/32/48px) & native SVG Hyprcursor (.hlc) pack.

Crafted in deep Charred Cedar (#1c1918), Kyoto Midnight (#12131a), warm Hinoki Gold
(#d9a752), Andon Lantern Amber (#e8924b), Natural Washi (#fcfaf6), and Torii Vermilion
(#c84630), featuring an 8-frame rotating Enso (円相) brush-stroke Zen circle spinner
for `wait` and `progress`.

Requirements:
  - rsvg-convert (librsvg)
  - Pillow (`uv run --with pillow python3 cursors/build-cursors.py`)
"""

from __future__ import annotations

import math
import os
import struct
import subprocess
import tempfile
import zipfile
from pathlib import Path

from PIL import Image

THEME_NAME = "Heiwa-Hinoki"
THEME_COMMENT = "HEIWA (平和) Charred Cedar, Hinoki Gold & Torii Vermilion cursor theme for Omarchy"

MIDNIGHT = "#12131a"
CEDAR = "#1c1918"
CEDAR_MID = "#2c2522"
HINOKI = "#d9a752"
BRIGHT_HINOKI = "#e8bd78"
AMBER = "#e8924b"
VERMILION = "#c84630"
BRIGHT_VERMILION = "#e0533c"
BAMBOO = "#637d68"
INDIGO = "#5a7691"
WASHI = "#fcfaf6"
WASHI_DIM = "#ede8df"

SIZES = (24, 32, 48)
FRAME_DELAY_MS = 90

OVERRIDES: dict[str, list[str]] = {
    "alias": ["3085a0e285430894940527032f8b26df", "dnd-link", "link"],
    "all-resize": ["all-scroll", "fleur", "size_all"],
    "col-resize": ["split_h"],
    "context-menu": ["dnd-ask"],
    "copy": ["1081e37283d90000800003c07f3ef6bf", "dnd-copy"],
    "crosshair": ["cross", "cross_reverse", "diamond_cross", "tcross"],
    "default": ["X_cursor", "arrow", "dnd-move", "left_ptr", "move", "top_left_arrow"],
    "ew-resize": ["e-resize", "h_double_arrow", "left_side", "right_side", "sb_h_double_arrow", "size_hor", "w-resize"],
    "grab": ["hand1", "openhand"],
    "grabbing": ["closedhand", "dnd-none"],
    "help": ["d9ce0ab605698f320427677b458ad60b", "question_arrow", "whats_this"],
    "nesw-resize": ["bottom_left_corner", "fd_double_arrow", "ne-resize", "size_bdiag", "sw-resize", "top_right_corner"],
    "not-allowed": ["03b6e0fcb3499374a867c041f52298f0", "crossed_circle", "forbidden", "no-drop"],
    "ns-resize": ["bottom_side", "n-resize", "s-resize", "sb_v_double_arrow", "size_ver", "top_side", "v_double_arrow"],
    "nwse-resize": ["bd_double_arrow", "bottom_right_corner", "nw-resize", "se-resize", "size_fdiag", "top_left_corner"],
    "pointer": ["9d800788f1b08800ae810202380a0822", "e29285e634086352946a0e7090d73106", "hand", "hand2", "pointing_hand"],
    "progress": ["08e8e1c95fe2fc01f976f1e063a24ccd", "3ecb610c1bf2410f44200f48c40d3599", "half-busy", "left_ptr_watch"],
    "row-resize": ["split_v"],
    "text": ["ibeam", "xterm"],
    "wait": ["watch"],
}

# Hotspots on 32x32 viewBox -> (hx, hy)
HOTSPOTS: dict[str, tuple[float, float]] = {
    "default": (4.0, 3.0),
    "pointer": (11.0, 3.0),
    "text": (16.0, 16.0),
    "vertical-text": (16.0, 16.0),
    "crosshair": (16.0, 16.0),
    "cell": (16.0, 16.0),
    "grab": (16.0, 14.0),
    "grabbing": (16.0, 15.0),
    "all-resize": (16.0, 16.0),
    "ew-resize": (16.0, 16.0),
    "ns-resize": (16.0, 16.0),
    "nwse-resize": (16.0, 16.0),
    "nesw-resize": (16.0, 16.0),
    "col-resize": (16.0, 16.0),
    "row-resize": (16.0, 16.0),
    "not-allowed": (16.0, 16.0),
    "help": (4.0, 3.0),
    "context-menu": (4.0, 3.0),
    "copy": (4.0, 3.0),
    "alias": (4.0, 3.0),
    "zoom-in": (14.0, 14.0),
    "zoom-out": (14.0, 14.0),
    "wait": (16.0, 16.0),
    "progress": (4.0, 3.0),
}


def svg_wrap(body: str) -> str:
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 32 32">\n'
        "  <defs>\n"
        '    <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">\n'
        '      <feDropShadow dx="0" dy="1" stdDeviation="0.85" flood-color="#08080c" flood-opacity="0.78"/>\n'
        "    </filter>\n"
        '    <linearGradient id="hinokiGrad" x1="0%" y1="0%" x2="100%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="{WASHI}"/>\n'
        f'      <stop offset="38%" stop-color="{HINOKI}"/>\n'
        f'      <stop offset="100%" stop-color="{AMBER}"/>\n'
        "    </linearGradient>\n"
        '    <linearGradient id="ensoGrad" x1="0%" y1="0%" x2="100%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="{BRIGHT_HINOKI}"/>\n'
        f'      <stop offset="55%" stop-color="{AMBER}"/>\n'
        f'      <stop offset="100%" stop-color="{VERMILION}"/>\n'
        "    </linearGradient>\n"
        "  </defs>\n"
        f'  <g filter="url(#shadow)">\n{body}\n  </g>\n'
        "</svg>\n"
    )


def arrow_body(scale: float = 1.0) -> str:
    """Sculpted Charred Cedar & Hinoki Gold pointer with Torii Vermilion inlay accent."""
    tf = f' transform="scale({scale:.3f})"' if scale != 1.0 else ""
    return (
        f'    <g{tf}>\n'
        f'      <path d="M 4 3 L 4 24.6 L 9.8 19.3 L 13.5 27.6 L 16.9 26.0 L 13.2 17.8 L 20.6 17.8 Z"'
        f' fill="{CEDAR}" stroke="url(#hinokiGrad)" stroke-width="1.65" stroke-linejoin="round"/>\n'
        f'      <path d="M 5.8 6.4 L 5.8 19.7 L 9.4 16.6 L 15.8 16.6 Z" fill="{CEDAR_MID}" opacity="0.88"/>\n'
        f'      <path d="M 5.4 5.2 L 11.4 11.2" stroke="{BRIGHT_HINOKI}" stroke-width="0.95" stroke-linecap="round" opacity="0.85"/>\n'
        f'      <circle cx="5.0" cy="4.4" r="1.05" fill="{BRIGHT_VERMILION}"/>\n'
        "    </g>"
    )


def enso_spinner_svg(cx: float, cy: float, r: float, frame_idx: int) -> str:
    """1 of 8 rotating Enso (円相) Zen brush-stroke circle frames.

    Builds a hand-brushed tapered crescent ring (thick calligraphic belly, wispy tail,
    open Zen gap) in Hinoki Gold -> Lantern Amber with a vermilion hanko accent dot.
    """
    angle = frame_idx * 45.0
    # Construct a tapered brush stroke polygon along a 295-degree arc (65-degree Zen opening)
    steps = 22
    arc_span = 292.0
    outer_pts: list[tuple[float, float]] = []
    inner_pts: list[tuple[float, float]] = []
    for i in range(steps + 1):
        t = i / steps  # 0 = brush start (bold head), 1 = tapered dry-brush tail
        deg = t * arc_span
        rad = math.radians(deg)
        # Calligraphic brush pressure profile: firm rounded start, rich belly, wispy dry tail
        half_w = r * (0.23 * math.sin(math.pi * (t ** 0.72)) + 0.045 * (1.0 - t))
        if t < 0.08:
            half_w = max(half_w, r * (0.11 + t * 1.1))
        ro = r + half_w
        ri = max(1.0, r - half_w)
        outer_pts.append((cx + ro * math.cos(rad), cy + ro * math.sin(rad)))
        inner_pts.append((cx + ri * math.cos(rad), cy + ri * math.sin(rad)))

    poly_pts = outer_pts + list(reversed(inner_pts))
    pts_str = " ".join(f"{x:.2f},{y:.2f}" for x, y in poly_pts)

    # Secondary wispy dry-brush tail hair continuing slightly into the Zen gap
    a_tail0 = math.radians(arc_span - 14.0)
    a_tail1 = math.radians(arc_span + 16.0)
    tx0, ty0 = cx + r * math.cos(a_tail0), cy + r * math.sin(a_tail0)
    tx1, ty1 = cx + (r + 0.4) * math.cos(a_tail1), cy + (r + 0.4) * math.sin(a_tail1)

    # Small vermilion hanko seal dot nestled inside the Zen opening
    gap_rad = math.radians(arc_span + 36.0)
    hx = cx + r * math.cos(gap_rad)
    hy = cy + r * math.sin(gap_rad)
    hanko_r = max(1.15, r * 0.16)

    return (
        f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r + 2.2:.1f}" fill="{MIDNIGHT}" fill-opacity="0.88" stroke="{CEDAR_MID}" stroke-width="1"/>\n'
        f'    <g transform="rotate({angle:.1f} {cx:.1f} {cy:.1f})">\n'
        f'      <polygon points="{pts_str}" fill="url(#ensoGrad)"/>\n'
        f'      <path d="M {tx0:.2f} {ty0:.2f} A {r:.2f} {r:.2f} 0 0 1 {tx1:.2f} {ty1:.2f}" fill="none" stroke="{BRIGHT_HINOKI}" stroke-width="0.95" stroke-linecap="round" opacity="0.72"/>\n'
        f'      <rect x="{hx - hanko_r:.2f}" y="{hy - hanko_r:.2f}" width="{hanko_r * 2:.2f}" height="{hanko_r * 2:.2f}" rx="0.5" fill="{BRIGHT_VERMILION}"/>\n'
        "    </g>\n"
        f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{max(1.2, r * 0.16):.2f}" fill="{WASHI}" opacity="0.82"/>'
    )


def build_svg_map() -> dict[str, list[str]]:
    svgs: dict[str, list[str]] = {}

    # 1. default
    svgs["default"] = [svg_wrap(arrow_body())]

    # 2. pointer (graceful charred-cedar & Hinoki gold pointing hand)
    svgs["pointer"] = [svg_wrap(
        f'    <path d="M 11 3.5 C 12.6 3.5 13.5 4.5 13.5 6 L 13.5 12.5 L 15.8 11.4 C 17 11 18.2 11.7 18.4 13 L 20.5 12.6 C 21.7 12.4 22.7 13.2 22.8 14.4 L 24.4 14.3 C 25.5 14.3 26.2 15.2 26.2 16.4 L 25.8 22.2 C 25.6 25.6 23.0 28.0 19.4 28.0 L 14.5 28.0 C 11.4 28.0 9.6 26.2 8.2 23.5 L 5.4 18.2 C 4.7 16.9 5.3 15.4 6.6 15.0 C 7.7 14.7 8.6 15.3 9.2 16.2 L 9.2 6 C 9.2 4.5 10.0 3.5 11 3.5 Z"'
        f' fill="{CEDAR}" stroke="url(#hinokiGrad)" stroke-width="1.6" stroke-linejoin="round"/>\n'
        f'    <line x1="14.5" y1="16" x2="14.5" y2="23" stroke="{HINOKI}" stroke-width="1.1" stroke-linecap="round" opacity="0.72"/>\n'
        f'    <line x1="18.2" y1="16.5" x2="18.2" y2="23" stroke="{HINOKI}" stroke-width="1.1" stroke-linecap="round" opacity="0.72"/>\n'
        f'    <line x1="21.8" y1="17.5" x2="21.8" y2="22.8" stroke="{HINOKI}" stroke-width="1.1" stroke-linecap="round" opacity="0.72"/>\n'
        f'    <circle cx="11.3" cy="5.2" r="1.05" fill="{BRIGHT_VERMILION}"/>'
    )]

    # 3. text (Hinoki brush-serif I-beam)
    svgs["text"] = [svg_wrap(
        f'    <path d="M 11.5 5.5 L 20.5 5.5 M 11.5 26.5 L 20.5 26.5 M 16 5.5 L 16 26.5"'
        f' stroke="{MIDNIGHT}" stroke-width="4.4" stroke-linecap="round"/>\n'
        f'    <path d="M 12 5.5 L 20 5.5 M 12 26.5 L 20 26.5 M 16 5.5 L 16 26.5"'
        f' stroke="{HINOKI}" stroke-width="1.8" stroke-linecap="round"/>\n'
        f'    <line x1="13.8" y1="16" x2="18.2" y2="16" stroke="{BRIGHT_VERMILION}" stroke-width="1.4" stroke-linecap="round"/>'
    )]

    # 4. vertical-text
    svgs["vertical-text"] = [svg_wrap(
        f'    <path d="M 5.5 11.5 L 5.5 20.5 M 26.5 11.5 L 26.5 20.5 M 5.5 16 L 26.5 16"'
        f' stroke="{MIDNIGHT}" stroke-width="4.4" stroke-linecap="round"/>\n'
        f'    <path d="M 5.5 12 L 5.5 20 M 26.5 12 L 26.5 20 M 5.5 16 L 26.5 16"'
        f' stroke="{HINOKI}" stroke-width="1.8" stroke-linecap="round"/>\n'
        f'    <line x1="16" y1="13.8" x2="16" y2="18.2" stroke="{BRIGHT_VERMILION}" stroke-width="1.4" stroke-linecap="round"/>'
    )]

    # 5. crosshair (shoji kumiko precision sight)
    svgs["crosshair"] = [svg_wrap(
        f'    <circle cx="16" cy="16" r="8.2" fill="none" stroke="{MIDNIGHT}" stroke-width="3.6"/>\n'
        f'    <path d="M 16 3.5 L 16 11 M 16 21 L 16 28.5 M 3.5 16 L 11 16 M 21 16 L 28.5 16"'
        f' stroke="{MIDNIGHT}" stroke-width="3.8" stroke-linecap="round"/>\n'
        f'    <circle cx="16" cy="16" r="8.2" fill="none" stroke="{HINOKI}" stroke-width="1.4" stroke-dasharray="6.5 6.4"/>\n'
        f'    <path d="M 16 4 L 16 11.2 M 16 20.8 L 16 28 M 4 16 L 11.2 16 M 20.8 16 L 28 16"'
        f' stroke="{AMBER}" stroke-width="1.7" stroke-linecap="round"/>\n'
        f'    <circle cx="16" cy="16" r="1.8" fill="{BRIGHT_VERMILION}"/>'
    )]

    # 6. cell
    svgs["cell"] = [svg_wrap(
        f'    <path d="M 13 5 L 19 5 L 19 13 L 27 13 L 27 19 L 19 19 L 19 27 L 13 27 L 13 19 L 5 19 L 5 13 L 13 13 Z"'
        f' fill="{CEDAR}" stroke="{HINOKI}" stroke-width="1.6" stroke-linejoin="round"/>\n'
        f'    <circle cx="16" cy="16" r="1.5" fill="{WASHI}"/>'
    )]

    # 7. grab
    svgs["grab"] = [svg_wrap(
        f'    <path d="M 11.5 13 L 11.5 7.5 C 11.5 6.3 13.5 6.3 13.5 7.5 L 13.5 12.2 L 15 12.2 L 15 6.2 C 15 5 17 5 17 6.2 L 17 12.2 L 18.5 12.2 L 18.5 7.2 C 18.5 6 20.5 6 20.5 7.2 L 20.5 12.8 L 22 12.8 L 22 9.4 C 22 8.2 24 8.2 24 9.4 L 24 19.2 C 24 23.6 21 26.5 16.5 26.5 L 13.6 26.5 C 10.6 26.5 8.5 24.4 7.5 21.4 L 5.8 16.8 C 5.3 15.6 6.2 14.5 7.4 14.7 C 8.4 14.9 9.1 15.6 9.8 16.6 L 9.8 13 C 9.8 11.8 11.5 11.8 11.5 13 Z"'
        f' fill="{CEDAR}" stroke="url(#hinokiGrad)" stroke-width="1.55" stroke-linejoin="round"/>'
    )]

    # 8. grabbing
    svgs["grabbing"] = [svg_wrap(
        f'    <path d="M 9.2 14.5 C 9.2 12.8 11.2 12.2 12.4 13.0 C 12.8 11.6 15.0 11.4 16.1 12.4 C 16.8 11.4 19.0 11.5 19.8 12.7 C 20.8 12.0 22.8 12.6 23.0 14.4 L 23.2 20.2 C 23.2 24.0 20.4 26.5 16.4 26.5 L 13.8 26.5 C 10.4 26.5 8.2 24.0 7.6 20.5 L 7.2 16.8 C 7.0 15.2 8.1 14.3 9.2 14.5 Z"'
        f' fill="{CEDAR}" stroke="url(#hinokiGrad)" stroke-width="1.6" stroke-linejoin="round"/>\n'
        f'    <line x1="12.6" y1="15.2" x2="12.6" y2="19.8" stroke="{HINOKI}" stroke-width="1.1" stroke-linecap="round"/>\n'
        f'    <line x1="16.2" y1="14.8" x2="16.2" y2="19.8" stroke="{HINOKI}" stroke-width="1.1" stroke-linecap="round"/>\n'
        f'    <line x1="19.7" y1="15.2" x2="19.7" y2="19.8" stroke="{HINOKI}" stroke-width="1.1" stroke-linecap="round"/>'
    )]

    # 9. all-resize
    svgs["all-resize"] = [svg_wrap(
        f'    <path d="M 16 3 L 20.5 8.5 L 17.8 8.5 L 17.8 14.2 L 23.5 14.2 L 23.5 11.5 L 29 16 L 23.5 20.5 L 23.5 17.8 L 17.8 17.8 L 17.8 23.5 L 20.5 23.5 L 16 29 L 11.5 23.5 L 14.2 23.5 L 14.2 17.8 L 8.5 17.8 L 8.5 20.5 L 3 16 L 8.5 11.5 L 8.5 14.2 L 14.2 14.2 L 14.2 8.5 L 11.5 8.5 Z"'
        f' fill="{CEDAR}" stroke="url(#hinokiGrad)" stroke-width="1.5" stroke-linejoin="round"/>\n'
        f'    <circle cx="16" cy="16" r="2.0" fill="{BRIGHT_VERMILION}"/>'
    )]

    # 10-13. Directional double arrows
    def double_arrow(rot: int) -> str:
        return svg_wrap(
            f'    <g transform="rotate({rot} 16 16)">\n'
            f'      <path d="M 3.5 16 L 10.5 10.5 L 10.5 13.8 L 21.5 13.8 L 21.5 10.5 L 28.5 16 L 21.5 21.5 L 21.5 18.2 L 10.5 18.2 L 10.5 21.5 Z"'
            f' fill="{CEDAR}" stroke="url(#hinokiGrad)" stroke-width="1.6" stroke-linejoin="round"/>\n'
            f'      <circle cx="16" cy="16" r="1.4" fill="{BRIGHT_VERMILION}"/>\n'
            "    </g>"
        )

    svgs["ew-resize"] = [double_arrow(0)]
    svgs["ns-resize"] = [double_arrow(90)]
    svgs["nwse-resize"] = [double_arrow(45)]
    svgs["nesw-resize"] = [double_arrow(-45)]

    # 14. col-resize & 15. row-resize
    def split_resize(rot: int) -> str:
        return svg_wrap(
            f'    <g transform="rotate({rot} 16 16)">\n'
            f'      <rect x="14.5" y="4.5" width="3" height="23" rx="1.2" fill="{CEDAR}" stroke="{AMBER}" stroke-width="1.4"/>\n'
            f'      <path d="M 3.5 16 L 10 11 L 10 14 L 13 14 L 13 18 L 10 18 L 10 21 Z"'
            f' fill="{CEDAR}" stroke="{HINOKI}" stroke-width="1.4" stroke-linejoin="round"/>\n'
            f'      <path d="M 28.5 16 L 22 11 L 22 14 L 19 14 L 19 18 L 22 18 L 22 21 Z"'
            f' fill="{CEDAR}" stroke="{HINOKI}" stroke-width="1.4" stroke-linejoin="round"/>\n'
            "    </g>"
        )

    svgs["col-resize"] = [split_resize(0)]
    svgs["row-resize"] = [split_resize(90)]

    # 16. not-allowed (Torii Vermilion #c84630)
    svgs["not-allowed"] = [svg_wrap(
        f'    <circle cx="16" cy="16" r="10.2" fill="{MIDNIGHT}" stroke="{VERMILION}" stroke-width="2.6"/>\n'
        f'    <circle cx="16" cy="16" r="8.1" fill="none" stroke="{BRIGHT_HINOKI}" stroke-width="0.7" opacity="0.45"/>\n'
        f'    <line x1="9.2" y1="9.2" x2="22.8" y2="22.8" stroke="{BRIGHT_VERMILION}" stroke-width="2.6" stroke-linecap="round"/>\n'
        f'    <line x1="9.8" y1="9.8" x2="22.2" y2="22.2" stroke="{WASHI}" stroke-width="0.7" stroke-linecap="round" opacity="0.45"/>'
    )]

    # 17. help
    svgs["help"] = [svg_wrap(
        arrow_body(0.84) + "\n"
        f'    <circle cx="23.5" cy="23.5" r="6.2" fill="{MIDNIGHT}" stroke="{HINOKI}" stroke-width="1.5"/>\n'
        f'    <path d="M 21.5 21.6 C 21.5 20.1 22.5 19.4 23.6 19.4 C 24.8 19.4 25.5 20.2 25.5 21.2 C 25.5 22.1 24.8 22.6 23.9 23.1 C 23.5 23.4 23.4 23.8 23.4 24.4" fill="none" stroke="{WASHI}" stroke-width="1.6" stroke-linecap="round"/>\n'
        f'    <circle cx="23.5" cy="26.7" r="1.05" fill="{BRIGHT_VERMILION}"/>'
    )]

    # 18. context-menu
    svgs["context-menu"] = [svg_wrap(
        arrow_body(0.84) + "\n"
        f'    <rect x="17.8" y="18.2" width="11.4" height="10.8" rx="2.0" fill="{MIDNIGHT}" stroke="{HINOKI}" stroke-width="1.4"/>\n'
        f'    <line x1="20.2" y1="21.2" x2="26.8" y2="21.2" stroke="{WASHI}" stroke-width="1.3" stroke-linecap="round"/>\n'
        f'    <line x1="20.2" y1="23.6" x2="26.8" y2="23.6" stroke="{AMBER}" stroke-width="1.3" stroke-linecap="round"/>\n'
        f'    <line x1="20.2" y1="26.0" x2="24.8" y2="26.0" stroke="{WASHI_DIM}" stroke-width="1.3" stroke-linecap="round"/>'
    )]

    # 19. copy
    svgs["copy"] = [svg_wrap(
        arrow_body(0.84) + "\n"
        f'    <circle cx="23.5" cy="23.5" r="6.2" fill="{MIDNIGHT}" stroke="{BAMBOO}" stroke-width="1.6"/>\n'
        f'    <path d="M 23.5 20.2 L 23.5 26.8 M 20.2 23.5 L 26.8 23.5" stroke="{WASHI}" stroke-width="1.8" stroke-linecap="round"/>'
    )]

    # 20. alias
    svgs["alias"] = [svg_wrap(
        arrow_body(0.84) + "\n"
        f'    <circle cx="23.5" cy="23.5" r="6.2" fill="{MIDNIGHT}" stroke="{INDIGO}" stroke-width="1.6"/>\n'
        f'    <path d="M 20.6 26.0 C 20.6 22.8 22.4 21.5 25.8 21.5 M 23.8 19.4 L 26.2 21.5 L 23.8 23.6" fill="none" stroke="{WASHI}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
    )]

    # 21. zoom-in & 22. zoom-out
    def zoom_svg(plus: bool) -> str:
        inner = (
            f'    <path d="M 13.5 10.2 L 13.5 16.8 M 10.2 13.5 L 16.8 13.5" stroke="{WASHI}" stroke-width="1.7" stroke-linecap="round"/>'
            if plus
            else f'    <path d="M 10.2 13.5 L 16.8 13.5" stroke="{WASHI}" stroke-width="1.7" stroke-linecap="round"/>'
        )
        return svg_wrap(
            f'    <line x1="20.2" y1="20.2" x2="27.2" y2="27.2" stroke="{MIDNIGHT}" stroke-width="5.0" stroke-linecap="round"/>\n'
            f'    <line x1="20.2" y1="20.2" x2="27.2" y2="27.2" stroke="{HINOKI}" stroke-width="2.4" stroke-linecap="round"/>\n'
            f'    <circle cx="13.5" cy="13.5" r="8.4" fill="{CEDAR}" stroke="url(#hinokiGrad)" stroke-width="1.8"/>\n'
            + inner
        )

    svgs["zoom-in"] = [zoom_svg(True)]
    svgs["zoom-out"] = [zoom_svg(False)]

    # 23. wait (8-frame rotating Enso brush-stroke Zen circle)
    svgs["wait"] = [svg_wrap(enso_spinner_svg(16.0, 16.0, 9.2, i)) for i in range(8)]

    # 24. progress (Hinoki pointer + 8-frame rotating Enso brush-stroke Zen circle)
    svgs["progress"] = [
        svg_wrap(arrow_body(0.84) + "\n" + enso_spinner_svg(23.2, 23.2, 5.2, i))
        for i in range(8)
    ]

    return svgs


def render_svg_to_rgba(svg_content: str, size: int, tmp_dir: Path) -> Image.Image:
    svg_file = tmp_dir / "cursor.svg"
    png_file = tmp_dir / f"cursor_{size}.png"
    svg_file.write_text(svg_content, encoding="utf-8")
    subprocess.run(
        ["rsvg-convert", "-w", str(size), "-h", str(size), str(svg_file), "-o", str(png_file)],
        check=True,
    )
    return Image.open(png_file).convert("RGBA")


def write_xcursor(out_path: Path, frames_by_size: list[tuple[int, int, int, int, Image.Image]]) -> None:
    """Write a standard XCursor binary file (magic Xcur, 32-bit premultiplied ARGB chunks)."""
    ntoc = len(frames_by_size)
    toc_offset = 16
    data_offset = toc_offset + ntoc * 12

    toc_entries = bytearray()
    chunks = bytearray()
    cursor_pos = data_offset

    for nominal_size, hx, hy, delay, img in frames_by_size:
        w, h = img.size
        raw = img.tobytes("raw", "RGBA")
        pixels = bytearray(w * h * 4)
        for i in range(0, len(raw), 4):
            r, g, b, a = raw[i], raw[i + 1], raw[i + 2], raw[i + 3]
            if a == 0:
                pr = pg = pb = 0
            elif a == 255:
                pr, pg, pb = r, g, b
            else:
                pr = (r * a + 127) // 255
                pg = (g * a + 127) // 255
                pb = (b * a + 127) // 255
            pixels[i] = pb
            pixels[i + 1] = pg
            pixels[i + 2] = pr
            pixels[i + 3] = a

        toc_entries += struct.pack("<III", 0xFFFD0002, nominal_size, cursor_pos)
        chunk_hdr = struct.pack(
            "<IIIIIIIII",
            36,
            0xFFFD0002,
            nominal_size,
            1,
            w,
            h,
            hx,
            hy,
            delay,
        )
        chunks += chunk_hdr + pixels
        cursor_pos += 36 + len(pixels)

    header = struct.pack("<4sIII", b"Xcur", 16, 0x10000, ntoc)
    out_path.write_bytes(header + toc_entries + chunks)


def write_hlc(
    out_path: Path,
    name: str,
    svg_frames: list[str],
    hx_norm: float,
    hy_norm: float,
    overrides: list[str],
) -> None:
    """Package a native SVG Hyprcursor (.hlc) zip archive."""
    meta_lines = [
        "resize_algorithm = none",
        f"hotspot_x = {hx_norm:.4f}",
        f"hotspot_y = {hy_norm:.4f}",
    ]
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        if len(svg_frames) == 1:
            fname = f"{name}.svg"
            meta_lines.append(f"define_size = 0, {fname}")
            zf.writestr(fname, svg_frames[0])
        else:
            for idx, frame in enumerate(svg_frames):
                fname = f"{name}_{idx:02d}.svg"
                meta_lines.append(f"define_size = 0, {fname}, {FRAME_DELAY_MS}")
                zf.writestr(fname, frame)
        for ov in overrides:
            meta_lines.append(f"define_override = {ov}")
        zf.writestr("meta.hl", "\n".join(meta_lines) + "\n")


def main() -> int:
    base_dir = Path(__file__).resolve().parent / THEME_NAME
    xcur_dir = base_dir / "cursors"
    hcur_dir = base_dir / "hyprcursors"
    xcur_dir.mkdir(parents=True, exist_ok=True)
    hcur_dir.mkdir(parents=True, exist_ok=True)

    (base_dir / "index.theme").write_text(
        f"[Icon Theme]\nName={THEME_NAME}\nComment={THEME_COMMENT}\nInherits=Adwaita\n",
        encoding="utf-8",
    )
    (base_dir / "manifest.hl").write_text(
        f"name = {THEME_NAME}\n"
        f"description = {THEME_COMMENT}\n"
        "version = 1.0\n"
        "cursors_directory = hyprcursors\n",
        encoding="utf-8",
    )

    svg_map = build_svg_map()

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        for name, frames in svg_map.items():
            hx32, hy32 = HOTSPOTS[name]
            hx_norm = hx32 / 32.0
            hy_norm = hy32 / 32.0
            overrides = OVERRIDES.get(name, [])

            xcursor_frames: list[tuple[int, int, int, int, Image.Image]] = []
            for size in SIZES:
                hx = int(round(hx_norm * size))
                hy = int(round(hy_norm * size))
                delay = FRAME_DELAY_MS if len(frames) > 1 else 50
                for frame_svg in frames:
                    img = render_svg_to_rgba(frame_svg, size, tmp_path)
                    xcursor_frames.append((size, hx, hy, delay, img))
            write_xcursor(xcur_dir / name, xcursor_frames)

            for alias in overrides:
                link_path = xcur_dir / alias
                if link_path.exists() or link_path.is_symlink():
                    link_path.unlink()
                os.symlink(name, link_path)

            write_hlc(hcur_dir / f"{name}.hlc", name, frames, hx_norm, hy_norm, overrides)

    print(f"Built {len(svg_map)} XCursor binaries (24/32/48px) + {len(svg_map)} SVG Hyprcursors in {base_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
