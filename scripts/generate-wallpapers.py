#!/usr/bin/env python3
"""Generate all 30 high-DPI (2880x1800 @ 400 DPI, 0% cropped) HEIWA (平和) wallpapers.

Applies a unified "Japanese Serenity" filmic woodblock-print color grade,
subtle washi paper grain, and warm ambient lantern halation across all 10
curated Japan photographs, then mounts them in two architectural systems:
  - 20x Offset Woodblock & Shoji Framed Masters (heiwa_01..20_*.png)
      • 01–10: Serenity Woodblock Edition (odd = Art Left, even = Art Right)
      • 11–20: Sumi-e Nocturne Edition    (flipped orientation for full layout flexibility)
  - 10x Full-Width Centered Kakemono / Scroll Variants (heiwa_kakemono_01..10_*.png)
      • Multi-monitor-friendly centered scroll framing with pure #12131a outer edges

Usage:
  uv run --with pillow --with numpy python3 scripts/generate-wallpapers.py \
      --source-dir "/path/to/heiwa-source-photos" \
      --output-dir backgrounds
"""

from __future__ import annotations

import argparse
import concurrent.futures
import math
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

WIDTH = 2880
HEIGHT = 1800
DPI = (400, 400)

# HEIWA Japanese Serenity Palette
KYOTO_MIDNIGHT = (18, 19, 26)      # #12131a
CHARRED_CEDAR = (20, 19, 24)       # #141318
DARK_SURFACE = (25, 24, 29)        # #19181d
DARK_CEDAR = (28, 25, 24)          # #1c1918
TIMBER_FRAME = (36, 32, 31)        # #24201f
TIMBER_LIGHT = (58, 49, 44)        # #3a312c
INDIGO_SHADOW = (42, 45, 61)       # #2a2d3d
SLATE_MUTED = (107, 109, 124)      # #6b6d7c
WASHI_DIM = (182, 174, 162)        # #b6aea2
WASHI_WHITE = (237, 232, 223)      # #ede8df
PURE_WASHI = (252, 250, 246)       # #fcfaf6
LANTERN_AMBER = (232, 146, 75)     # #e8924b
HINOKI_GOLD = (217, 167, 82)       # #d9a752
BRIGHT_HINOKI = (232, 189, 120)    # #e8bd78
CEDAR_BARK = (140, 98, 57)         # #8c6239
HANKO_VERMILION = (200, 70, 48)    # #c84630
BRIGHT_VERMILION = (224, 83, 60)   # #e0533c
BAMBOO_GREEN = (74, 93, 78)        # #4a5d4e

THEME_SUBTITLE = "A JAPANESE SERENITY THEME FOR OMARCHY"
BUILT_BY_TEXT = "built by TECHAERIS"


@dataclass(frozen=True)
class SceneSpec:
    slug: str
    filename: str
    kanji: str
    location_short: str
    location_full: str
    coords: str
    motif: str          # "sakura" or "ginkgo"
    scene_mood: str     # "night", "dusk", "forest", "daylight", "crimson"


SCENES: list[SceneSpec] = [
    SceneSpec(
        slug="higashiyama",
        filename="tobias-reich-fqqneZ8Fwxs-unsplash.jpg",
        kanji="東山",
        location_short="HIGASHIYAMA",
        location_full="HIGASHIYAMA • KYOTO",
        coords="34° 59' 53'' N   135° 46' 51'' E",
        motif="ginkgo",
        scene_mood="night",
    ),
    SceneSpec(
        slug="ninenzaka",
        filename="sorasak-_UIN-pFfJ7c-unsplash.jpg",
        kanji="二年坂",
        location_short="NINENZAKA",
        location_full="NINENZAKA • KYOTO",
        coords="34° 59' 52'' N   135° 46' 50'' E",
        motif="sakura",
        scene_mood="dusk",
    ),
    SceneSpec(
        slug="yumeya",
        filename="deric-yu-EHm0_EbEf7Y-unsplash.jpg",
        kanji="夢屋",
        location_short="GION YUMEYA",
        location_full="GION • KYOTO",
        coords="35° 00' 14'' N   135° 46' 32'' E",
        motif="ginkgo",
        scene_mood="night",
    ),
    SceneSpec(
        slug="momiji_garden",
        filename="lucas-calloch-P-yzuyWFEIk-unsplash.jpg",
        kanji="紅葉",
        location_short="MOMIJI GARDEN",
        location_full="NANZEN-JI • KYOTO",
        coords="35° 00' 47'' N   135° 47' 42'' E",
        motif="ginkgo",
        scene_mood="forest",
    ),
    SceneSpec(
        slug="fushimi_inari",
        filename="lin-mei-NYyCqdBOKwc-unsplash.jpg",
        kanji="伏見稲荷",
        location_short="FUSHIMI INARI",
        location_full="FUSHIMI INARI • KYOTO",
        coords="34° 58' 02'' N   135° 46' 22'' E",
        motif="ginkgo",
        scene_mood="crimson",
    ),
    SceneSpec(
        slug="chureito_fuji",
        filename="fabio-montello-Y0A9rXbn4x0-unsplash.jpg",
        kanji="忠霊塔",
        location_short="MT. FUJI & CHUREITO",
        location_full="FUJIYOSHIDA • YAMANASHI",
        coords="35° 30' 04'' N   138° 48' 05'' E",
        motif="sakura",
        scene_mood="daylight",
    ),
    SceneSpec(
        slug="yokocho_lantern",
        filename="shigeki-wakabayashi-6nuz52vsbWc-unsplash.jpg",
        kanji="横丁",
        location_short="NIGHT ALLEY",
        location_full="SHINJUKU • TOKYO",
        coords="35° 41' 39'' N   139° 42' 16'' E",
        motif="ginkgo",
        scene_mood="night",
    ),
    SceneSpec(
        slug="koi_sanctuary",
        filename="jaipreet-singh-w7NUZ__mv70-unsplash.jpg",
        kanji="錦鯉",
        location_short="KOI SANCTUARY",
        location_full="ARASHIYAMA • KYOTO",
        coords="35° 01' 02'' N   135° 46' 58'' E",
        motif="sakura",
        scene_mood="forest",
    ),
    SceneSpec(
        slug="meiji_jingu",
        filename="moiz-k-malik-68aXi4RVhMQ-unsplash.jpg",
        kanji="明治神宮",
        location_short="MEIJI JINGU",
        location_full="SHIBUYA • TOKYO",
        coords="35° 40' 35'' N   139° 41' 58'' E",
        motif="ginkgo",
        scene_mood="forest",
    ),
    SceneSpec(
        slug="fujiden_alley",
        filename="clay-banks-hwLAI5lRhdM-unsplash.jpg",
        kanji="ふじでん",
        location_short="ASAKUSA ALLEY",
        location_full="TAITO • TOKYO",
        coords="35° 42' 53'' N   139° 47' 48'' E",
        motif="sakura",
        scene_mood="daylight",
    ),
]


def resolve_font_path(candidates: list[str], fallback_pattern: str) -> str:
    for name in candidates:
        try:
            out = subprocess.check_output(
                ["fc-match", "-f", "%{file}\n%{family}", name],
                text=True,
                stderr=subprocess.DEVNULL,
            ).strip().splitlines()
            if len(out) >= 2 and Path(out[0]).is_file():
                base = name.split(":")[0].lower()
                if base in out[1].lower():
                    return out[0]
        except Exception:
            continue
    out = subprocess.check_output(
        ["fc-match", "-f", "%{file}", fallback_pattern],
        text=True,
        stderr=subprocess.DEVNULL,
    ).strip()
    if out and Path(out).is_file():
        return out
    raise RuntimeError(f"Could not resolve font for {candidates}")


class FontBank:
    def __init__(self) -> None:
        self.serif_display = resolve_font_path(
            ["Noto Serif Display:weight=bold", "Noto Serif:weight=bold", "Georgia:weight=bold"],
            "serif:bold",
        )
        self.serif_reg = resolve_font_path(
            ["Noto Serif:weight=regular", "Garamond", "Georgia"],
            "serif",
        )
        self.sans_med = resolve_font_path(
            ["Adwaita Sans:weight=medium", "Century Gothic", "Liberation Sans"],
            "sans",
        )
        self.mono_reg = resolve_font_path(
            ["JetBrainsMono Nerd Font:weight=regular", "Adwaita Mono:weight=regular", "Liberation Mono"],
            "monospace",
        )
        self.mono_bold = resolve_font_path(
            ["JetBrainsMono Nerd Font:weight=bold", "Adwaita Mono:weight=bold", "Liberation Mono:weight=bold"],
            "monospace:bold",
        )
        # Noto Serif CJK JP (index 0 in NotoSerifCJK-*.ttc)
        self.jp_bold = self._find_cjk_path("NotoSerifCJK-Bold.ttc", "Noto Serif CJK JP:weight=bold")
        self.jp_semibold = self._find_cjk_path("NotoSerifCJK-SemiBold.ttc", "Noto Serif CJK JP:weight=semibold")
        self.jp_reg = self._find_cjk_path("NotoSerifCJK-Regular.ttc", "Noto Serif CJK JP:weight=regular")
        self._cache: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}

    @staticmethod
    def _find_cjk_path(filename: str, fc_query: str) -> str:
        direct = Path("/usr/share/fonts/noto-cjk") / filename
        if direct.is_file():
            return str(direct)
        return resolve_font_path([fc_query, "Noto Serif CJK JP", "Noto Sans CJK JP"], "serif:lang=ja")

    def get(self, kind: str, size: int) -> ImageFont.FreeTypeFont:
        key = (kind, size)
        if key not in self._cache:
            path = getattr(self, kind)
            # Index 0 is JP in NotoSerifCJK TTC collections
            if path.endswith(".ttc"):
                self._cache[key] = ImageFont.truetype(path, size, index=0)
            else:
                self._cache[key] = ImageFont.truetype(path, size)
        return self._cache[key]


def measure_tracked(font: ImageFont.FreeTypeFont, text: str, tracking: float) -> tuple[float, float]:
    if not text:
        return 0.0, 0.0
    total_w = 0.0
    max_h = 0.0
    for i, ch in enumerate(text):
        bbox = font.getbbox(ch)
        w = font.getlength(ch)
        total_w += w + (tracking if i < len(text) - 1 else 0.0)
        max_h = max(max_h, bbox[3] - bbox[1])
    return total_w, max_h


def draw_tracked_text(
    draw: ImageDraw.ImageDraw,
    pos: tuple[float, float],
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, ...],
    tracking: float = 0.0,
    align: str = "left",
) -> float:
    total_w, _ = measure_tracked(font, text, tracking)
    x, y = pos
    if align == "center":
        x -= total_w / 2.0
    elif align == "right":
        x -= total_w
    cur_x = x
    for i, ch in enumerate(text):
        draw.text((cur_x, y), ch, font=font, fill=fill)
        cur_x += font.getlength(ch) + (tracking if i < len(text) - 1 else 0.0)
    return total_w


# ---------------------------------------------------------------------------
# 1. Unified "Japanese Serenity" Woodblock-Print Filmic Grading Pipeline
# ---------------------------------------------------------------------------

def stylize_japanese_serenity(
    img: Image.Image,
    mood: str,
    seed: int,
    edition: str = "serenity",
) -> Image.Image:
    """Unify daylight and night scenes into a contemplative Japanese woodblock aesthetic.

    - Warm lantern / washi-paper amber highlights (#fcf3e3 / #f5e6cc)
    - Earthy midnight-indigo (#14151e) & charred cedar (#1c1918) deep shadows
    - Gentle dynamic-range compression to eliminate harsh digital contrast
    - Soft ambient halation around bright light sources
    - Subtle tactile natural washi paper micro-grain
    """
    rng = np.random.default_rng(seed)
    arr = np.asarray(img.convert("RGB"), dtype=np.float32) / 255.0
    h, w, _ = arr.shape

    # Compute perceptual luminance
    luma = 0.2126 * arr[..., 0] + 0.7152 * arr[..., 1] + 0.0722 * arr[..., 2]
    mean_l = float(np.mean(luma))
    p95_l = float(np.percentile(luma, 95))

    # 1. Adaptive exposure normalization so bright daylight & dark night share one tonal world
    if mood == "daylight":
        # Gently pull down bright daylight exposures into serene twilight-washi range
        target_gamma = 1.24 if mean_l > 0.45 else 1.16
        arr = np.power(np.clip(arr, 1e-5, 1.0), target_gamma)
        arr *= 0.90
    elif mood == "crimson":
        # Tame electric digital orange-red into authentic weathered temple vermilion
        arr = np.power(np.clip(arr, 1e-5, 1.0), 1.12)
        arr *= 0.94
    elif mood == "dusk":
        arr = np.power(np.clip(arr, 1e-5, 1.0), 1.08)
        arr *= 0.96
    elif mood == "forest":
        arr = np.power(np.clip(arr, 1e-5, 1.0), 1.06)
        arr *= 0.96
    else:  # "night"
        # Preserve moody lantern brilliance while slightly smoothing harsh peaks
        if p95_l > 0.85:
            arr *= 0.97

    # Sumi-e Nocturne companion edition: slightly deeper contemplative twilight balance
    if edition == "sumie":
        arr = np.power(np.clip(arr, 1e-5, 1.0), 1.10) * 0.93

    # 2. Filmic soft dynamic-range compression (toe lift + shoulder roll-off)
    # Prevents clipped whites and dead pure-black voids, giving woodblock ink tactility.
    toe_floor = 0.048 if edition == "serenity" else 0.042
    shoulder_ceil = 0.925 if edition == "serenity" else 0.895
    # Smooth shoulder compression above 0.72
    over = np.maximum(arr - 0.72, 0.0)
    arr = np.where(arr > 0.72, 0.72 + (over / (1.0 + over * 1.45)) * 0.88, arr)
    # Soft matte floor lift
    arr = toe_floor + arr * (shoulder_ceil - toe_floor)

    # 3. Refined mineral-pigment saturation control (eliminate garish digital chroma)
    luma2 = (0.2126 * arr[..., 0] + 0.7152 * arr[..., 1] + 0.0722 * arr[..., 2])[..., None]
    sat_factor = {
        "daylight": 0.78,
        "crimson": 0.74,
        "dusk": 0.84,
        "forest": 0.83,
        "night": 0.88,
    }.get(mood, 0.84)
    if edition == "sumie":
        sat_factor *= 0.84
    arr = luma2 + (arr - luma2) * sat_factor

    # Extra gentle taming of neon-blue skies in daylight/dusk shots toward slate indigo
    blue_excess = np.maximum(arr[..., 2] - np.maximum(arr[..., 0], arr[..., 1]), 0.0)
    arr[..., 2] -= blue_excess * (0.22 if mood in ("daylight", "dusk") else 0.12)
    arr[..., 0] += blue_excess * 0.05

    # 4. Split-tone woodblock color grading
    #    Deep shadows -> Midnight Indigo (#14151e) + Charred Cedar (#1c1918)
    #    Highlights   -> Lantern / Washi Paper Amber (#fcf3e3 / #f5e6cc)
    luma3 = 0.2126 * arr[..., 0] + 0.7152 * arr[..., 1] + 0.0722 * arr[..., 2]
    shadow_w = np.clip((0.38 - luma3) / 0.38, 0.0, 1.0) ** 1.65
    high_w = np.clip((luma3 - 0.42) / 0.58, 0.0, 1.0) ** 1.45
    mid_w = np.clip(1.0 - shadow_w - high_w, 0.0, 1.0)

    # Shadow target: blend of Midnight Indigo (#14151e) and Charred Cedar (#1c1918)
    sh_tint = np.array([22 / 255.0, 21 / 255.0, 29 / 255.0], dtype=np.float32)
    # Highlight warm paper/lantern target (#f5e6cc -> warm golden cream)
    hi_tint = np.array([250 / 255.0, 234 / 255.0, 206 / 255.0], dtype=np.float32)

    sh_strength = 0.34 if edition == "serenity" else 0.42
    hi_strength = 0.22 if edition == "serenity" else 0.26

    # Pull deep shadows gently toward indigo/charred cedar
    arr = arr * (1.0 - shadow_w[..., None] * sh_strength) + sh_tint * (shadow_w[..., None] * sh_strength)

    # Warm highlights toward lantern/paper amber via soft multiplicative-screen blend
    warm_hi = arr * (0.76 + 0.24 * hi_tint) + hi_tint * 0.08
    arr = arr * (1.0 - high_w[..., None] * hi_strength) + warm_hi * (high_w[..., None] * hi_strength)

    # Subtle warm woodblock midtone patina
    arr[..., 0] += mid_w * 0.014
    arr[..., 1] += mid_w * 0.005
    arr[..., 2] -= mid_w * 0.010
    arr = np.clip(arr, 0.0, 1.0)

    # 5. Soft ambient halation around lanterns / bright highlights
    hi_mask = np.clip((luma3 - 0.64) / 0.36, 0.0, 1.0) ** 1.8
    halo_rgb = np.zeros_like(arr)
    halo_rgb[..., 0] = hi_mask * 1.00   # Warm lantern amber glow
    halo_rgb[..., 1] = hi_mask * 0.78
    halo_rgb[..., 2] = hi_mask * 0.48
    halo_img = Image.fromarray((np.clip(halo_rgb, 0, 1) * 255).astype(np.uint8), mode="RGB")
    blur_r = max(12, int(min(w, h) * 0.022))
    halo_blur = np.asarray(halo_img.filter(ImageFilter.GaussianBlur(blur_r)), dtype=np.float32) / 255.0
    halo_strength = 0.24 if mood in ("night", "dusk") else 0.16
    if edition == "sumie":
        halo_strength += 0.05
    # Screen blend for natural optical halation
    arr = 1.0 - (1.0 - arr) * (1.0 - halo_blur * halo_strength)

    # 6. Delicate natural washi paper micro-grain & subtle fiber weave
    # Fine photographic/paper micro-grain
    grain = rng.normal(0.0, 0.0115, size=(h, w)).astype(np.float32)
    # Subtle horizontal & vertical kozo mulberry fibers (low-resolution stretched noise)
    fh = max(16, h // 4)
    fw = max(16, w // 36)
    h_fibers = rng.normal(0.0, 0.0065, size=(fh, fw)).astype(np.float32)
    h_fib_img = Image.fromarray(np.clip((h_fibers + 0.5) * 255, 0, 255).astype(np.uint8), mode="L")
    h_fib = (np.asarray(h_fib_img.resize((w, h), Image.Resampling.BILINEAR), dtype=np.float32) / 255.0) - 0.5

    fv_h = max(16, h // 32)
    fv_w = max(16, w // 4)
    v_fibers = rng.normal(0.0, 0.0045, size=(fv_h, fv_w)).astype(np.float32)
    v_fib_img = Image.fromarray(np.clip((v_fibers + 0.5) * 255, 0, 255).astype(np.uint8), mode="L")
    v_fib = (np.asarray(v_fib_img.resize((w, h), Image.Resampling.BILINEAR), dtype=np.float32) / 255.0) - 0.5

    paper_tex = grain + h_fib * 0.55 + v_fib * 0.45
    # Warm-tinted paper fiber slightly stronger in midtones/highlights
    arr[..., 0] += paper_tex * 1.05
    arr[..., 1] += paper_tex * 0.96
    arr[..., 2] += paper_tex * 0.84

    # Gentle woodblock print edge vignette inside the photograph
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xx / w - 0.5) * 2.0
    ny = (yy / h - 0.5) * 2.0
    rad2 = nx * nx * 0.82 + ny * ny * 0.95
    vig = 1.0 - np.clip((rad2 - 0.52) / 1.15, 0.0, 1.0) * 0.16
    arr *= vig[..., None]

    out = (np.clip(arr, 0.0, 1.0) * 255.0).astype(np.uint8)
    return Image.fromarray(out, mode="RGB")


# ---------------------------------------------------------------------------
# 2. Textured Shou Sugi Ban & Midnight Indigo Base Canvas
# ---------------------------------------------------------------------------

def make_shousugiban_canvas(seed: int, warm_center: tuple[float, float]) -> Image.Image:
    """Create a deep Charred Cedar (#141318) & Midnight Indigo (#12131a) wood-grain canvas.

    Outer 52px border smoothly settles to exact #12131a so multi-monitor edge extension
    is completely seamless and borderless on 16:9, 21:9, 32:9, and portrait displays.
    """
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:HEIGHT, 0:WIDTH].astype(np.float32)

    # Edge fade mask -> guarantees exact #12131a along outer 52px border
    edge_x = np.minimum(xx, WIDTH - 1 - xx)
    edge_y = np.minimum(yy, HEIGHT - 1 - yy)
    edge_mask = np.clip(np.minimum(edge_x, edge_y) / 52.0, 0.0, 1.0)

    # Subtle ambient warm lantern-cedar glow around the framed panel / typography
    nx = (xx / WIDTH) - warm_center[0]
    ny = (yy / HEIGHT) - warm_center[1]
    dist = np.sqrt((nx * 1.12) ** 2 + (ny * 1.45) ** 2)
    glow = (np.clip(1.0 - dist / 0.72, 0.0, 1.0) ** 2.2) * edge_mask

    # Subtle horizontal Shou Sugi Ban charred cedar wood-grain striations
    # Built by upsampling low-res anisotropic horizontal bands + fine streaks
    band_low = rng.normal(0.0, 1.0, size=(HEIGHT // 6, 48)).astype(np.float32)
    band_img = Image.fromarray(np.clip((band_low * 34 + 128), 0, 255).astype(np.uint8), mode="L")
    wood_grain = (np.asarray(band_img.resize((WIDTH, HEIGHT), Image.Resampling.BICUBIC), dtype=np.float32) - 128.0) / 34.0

    # Fine horizontal cedar micro-ridges
    streak_low = rng.normal(0.0, 1.0, size=(HEIGHT // 2, 120)).astype(np.float32)
    streak_img = Image.fromarray(np.clip((streak_low * 28 + 128), 0, 255).astype(np.uint8), mode="L")
    wood_fine = (np.asarray(streak_img.resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR), dtype=np.float32) - 128.0) / 28.0

    # Delicate washi fiber micro-grain
    washi = rng.normal(0.0, 1.05, size=(HEIGHT, WIDTH)).astype(np.float32)

    grain_total = (wood_grain * 1.65 + wood_fine * 0.95 + washi * 0.75) * edge_mask

    # Blend between Kyoto Midnight (#12131a) outer edges and Charred Cedar (#16151c) interior
    r = KYOTO_MIDNIGHT[0] + glow * 8.5 + edge_mask * 2.2 + grain_total * 0.95
    g = KYOTO_MIDNIGHT[1] + glow * 6.5 + edge_mask * 1.2 + grain_total * 0.85
    b = KYOTO_MIDNIGHT[2] + glow * 4.5 + edge_mask * 0.6 + grain_total * 0.90

    arr = np.stack([np.clip(r, 0, 255), np.clip(g, 0, 255), np.clip(b, 0, 255)], axis=-1).astype(np.uint8)
    return Image.fromarray(arr, mode="RGB").convert("RGBA")


# ---------------------------------------------------------------------------
# 3. Hand-Brushed Vertical Kanji Calligraphy ("平和"), Vermilion Hanko Stamp,
#    Kumiko Corner Joinery, & Botanical Motifs
# ---------------------------------------------------------------------------

def render_brushed_kanji(
    chars: str,
    font: ImageFont.FreeTypeFont,
    color: tuple[int, int, int],
    seed: int,
    line_gap: int = 16,
) -> Image.Image:
    """Render vertical Japanese kanji with organic shodo dry-brush & ink-fiber texture."""
    rng = np.random.default_rng(seed)

    # Render each glyph cleanly at 2x supersampling onto a generous alpha mask
    pad = 40
    glyph_imgs: list[Image.Image] = []
    max_w = 0
    total_h = 0
    for ch in chars:
        bbox = font.getbbox(ch)
        gw = bbox[2] - bbox[0]
        gh = bbox[3] - bbox[1]
        tmp = Image.new("L", (gw + pad * 2, gh + pad * 2), 0)
        td = ImageDraw.Draw(tmp)
        td.text((pad - bbox[0], pad - bbox[1]), ch, font=font, fill=255)
        glyph_imgs.append(tmp)
        max_w = max(max_w, tmp.width)
        total_h += tmp.height + line_gap

    total_h -= line_gap
    mask = Image.new("L", (max_w, total_h), 0)
    cur_y = 0
    for idx, gimg in enumerate(glyph_imgs):
        # Slight natural hand-brushed organic horizontal rhythm
        jitter_x = int(rng.integers(-4, 5))
        gx = (max_w - gimg.width) // 2 + jitter_x
        mask.paste(gimg, (gx, cur_y))
        cur_y += gimg.height + line_gap

    # Organic sumi-brush edge modulation (subtle displacement + dry-brush kasure fiber streaks)
    m = np.asarray(mask, dtype=np.float32) / 255.0
    mh, mw = m.shape

    # Smooth low-frequency displacement field (gentle hand-brush tremor)
    dx_low = rng.normal(0.0, 1.0, size=(max(8, mh // 26), max(8, mw // 26))).astype(np.float32)
    dy_low = rng.normal(0.0, 1.0, size=(max(8, mh // 26), max(8, mw // 26))).astype(np.float32)
    dx_img = Image.fromarray(np.clip(dx_low * 40 + 128, 0, 255).astype(np.uint8), mode="L").resize((mw, mh), Image.Resampling.BICUBIC)
    dy_img = Image.fromarray(np.clip(dy_low * 40 + 128, 0, 255).astype(np.uint8), mode="L").resize((mw, mh), Image.Resampling.BICUBIC)
    dx = ((np.asarray(dx_img, dtype=np.float32) - 128.0) / 40.0) * 1.8
    dy = ((np.asarray(dy_img, dtype=np.float32) - 128.0) / 40.0) * 1.8

    yy, xx = np.mgrid[0:mh, 0:mw].astype(np.float32)
    sx = np.clip(np.round(xx + dx).astype(np.int32), 0, mw - 1)
    sy = np.clip(np.round(yy + dy).astype(np.int32), 0, mh - 1)
    warped = m[sy, sx]

    # Dry-brush kasure (かすれ) vertical/diagonal bristle texture inside ink strokes
    bristle_low = rng.uniform(0.0, 1.0, size=(max(8, mh // 10), max(8, mw // 3))).astype(np.float32)
    bristle = np.asarray(
        Image.fromarray((bristle_low * 255).astype(np.uint8), mode="L").resize((mw, mh), Image.Resampling.BILINEAR),
        dtype=np.float32,
    ) / 255.0
    fine_paper = rng.normal(0.0, 0.055, size=(mh, mw)).astype(np.float32)

    # Preserve solid calligraphic core while giving edges subtle bristle absorption
    edge_zone = np.clip(1.0 - np.abs(warped - 0.5) * 2.0, 0.0, 1.0)
    kasure = 0.87 + 0.13 * bristle + fine_paper - edge_zone * 0.10 * (1.0 - bristle)
    alpha = np.clip(warped * kasure, 0.0, 1.0)

    # Assemble RGBA with subtle warm ink variation
    rgba = np.zeros((mh, mw, 4), dtype=np.uint8)
    rgba[..., 0] = np.clip(color[0] + fine_paper * 14, 0, 255).astype(np.uint8)
    rgba[..., 1] = np.clip(color[1] + fine_paper * 12, 0, 255).astype(np.uint8)
    rgba[..., 2] = np.clip(color[2] + fine_paper * 10, 0, 255).astype(np.uint8)
    rgba[..., 3] = (alpha * 244).astype(np.uint8)
    return Image.fromarray(rgba, mode="RGBA")


def render_hanko_stamp(size: int, font_path: str, seed: int) -> Image.Image:
    """Render an authentic carved square vermilion red Hanko seal stamp (判子) reading '平和'."""
    rng = np.random.default_rng(seed)
    scale = 2
    s = size * scale
    canvas = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)

    # Outer carved vermilion seal body (rounded square, traditional shu-bun / haku-bun hybrid)
    m = int(s * 0.05)
    r_corner = int(s * 0.12)
    d.rounded_rectangle([m, m, s - m, s - m], radius=r_corner, fill=(*HANKO_VERMILION, 242))

    # Carved inner recess frame (creates crisp white-space/negative border inside vermilion)
    im = int(s * 0.13)
    d.rounded_rectangle(
        [im, im, s - im, s - im],
        radius=max(4, r_corner - 6),
        outline=(18, 19, 26, 200),
        width=max(3, int(s * 0.025)),
    )

    # Carved vertical '平和' characters in traditional seal-impression negative (washi-tinted cutout)
    # Using Bold CJK Serif tightly centered vertically in the seal square
    f_size = int(s * 0.355)
    f_seal = ImageFont.truetype(font_path, f_size, index=0) if font_path.endswith(".ttc") else ImageFont.truetype(font_path, f_size)

    top_char, bot_char = "平", "和"
    b1 = f_seal.getbbox(top_char)
    b2 = f_seal.getbbox(bot_char)
    w1, h1 = b1[2] - b1[0], b1[3] - b1[1]
    w2, h2 = b2[2] - b2[0], b2[3] - b2[1]
    gap = int(s * 0.035)
    tot_h = h1 + h2 + gap
    y1 = (s - tot_h) // 2 - b1[1]
    y2 = y1 + b1[1] + h1 + gap - b2[1]
    x1 = (s - w1) // 2 - b1[0]
    x2 = (s - w2) // 2 - b2[0]

    # Subtle carved stroke feel in warm off-white washi tone
    ink_cut = (244, 236, 224, 248)
    d.text((x1, y1), top_char, font=f_seal, fill=ink_cut)
    d.text((x2, y2), bot_char, font=f_seal, fill=ink_cut)

    # Subtle hand-stamped vermilion ink distress (tiny organic washi paper skips)
    arr = np.asarray(canvas, dtype=np.float32)
    noise_low = rng.uniform(0.0, 1.0, size=(s // 3, s // 3)).astype(np.float32)
    tex = np.asarray(
        Image.fromarray((noise_low * 255).astype(np.uint8), mode="L").resize((s, s), Image.Resampling.BILINEAR),
        dtype=np.float32,
    ) / 255.0
    fine = rng.uniform(0.0, 1.0, size=(s, s)).astype(np.float32)
    # Slight organic stamp pressure variation
    pressure = np.clip(0.84 + 0.24 * tex + 0.08 * (fine - 0.5), 0.70, 1.0)
    # Occasional microscopic paper pinholes in the vermilion ink
    pinholes = (tex * fine < 0.038).astype(np.float32)
    arr[..., 3] *= pressure * (1.0 - pinholes * 0.45)

    stamp = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), mode="RGBA")
    # Tiny authentic hand-stamp angle (-1.2 deg)
    stamp = stamp.rotate(-1.2, resample=Image.Resampling.BICUBIC, expand=False)
    return stamp.resize((size, size), Image.Resampling.LANCZOS)


def draw_kumiko_corner(
    draw: ImageDraw.ImageDraw,
    cx: int,
    cy: int,
    dx: int,
    dy: int,
    arm: int = 44,
    gold: tuple[int, int, int, int] = (*HINOKI_GOLD, 215),
    cedar: tuple[int, int, int, int] = (*CEDAR_BARK, 165),
) -> None:
    """Draw a delicate Japanese Kumiko wooden joinery corner flourish.

    (dx, dy) points inward along the frame edges: e.g. (+1, +1) for top-left.
    """
    # Outer L-bracket joinery rail
    p_corner = (cx, cy)
    p_x = (cx + dx * arm, cy)
    p_y = (cx, cy + dy * arm)
    draw.line([p_corner, p_x], fill=gold, width=2)
    draw.line([p_corner, p_y], fill=gold, width=2)

    # Inner stepped Kumiko lattice square (koshi / asanoha joinery motif)
    s1 = int(arm * 0.36)
    s2 = int(arm * 0.68)
    # Inner corner square
    q0 = (cx + dx * 6, cy + dy * 6)
    q1 = (cx + dx * s1, cy + dy * 6)
    q2 = (cx + dx * s1, cy + dy * s1)
    q3 = (cx + dx * 6, cy + dy * s1)
    draw.line([q0, q1, q2, q3, q0], fill=gold, width=1)
    # Diagonal joinery strut inside corner square
    draw.line([q0, q2], fill=cedar, width=1)
    draw.line([q1, q3], fill=cedar, width=1)

    # Stepped outer tick lines echoing shoji/kumiko joinery mortises
    draw.line([(cx + dx * s1, cy + dy * 6), (cx + dx * s2, cy + dy * 6)], fill=cedar, width=1)
    draw.line([(cx + dx * 6, cy + dy * s1), (cx + dx * 6, cy + dy * s2)], fill=cedar, width=1)
    # Tiny gold mortise pin at inner vertex
    draw.rectangle([q2[0] - 1, q2[1] - 1, q2[0] + 1, q2[1] + 1], fill=(*BRIGHT_HINOKI, 235))


def draw_botanical_motif(
    draw: ImageDraw.ImageDraw,
    cx: int,
    cy: int,
    motif: str,
    radius: int = 22,
) -> None:
    """Draw a subtle gold-line Ginkgo leaf (銀杏) or Sakura cherry blossom (桜)."""
    gold = (*HINOKI_GOLD, 185)
    soft_gold = (*BRIGHT_HINOKI, 125)
    if motif == "sakura":
        # 5-petal sakura blossom with signature notched petal tips
        for i in range(5):
            ang = math.radians(-90 + i * 72)
            a_l = ang - math.radians(24)
            a_r = ang + math.radians(24)
            a_m1 = ang - math.radians(9)
            a_m2 = ang + math.radians(9)
            pts = [
                (cx + math.cos(ang) * 4, cy + math.sin(ang) * 4),
                (cx + math.cos(a_l) * (radius * 0.72), cy + math.sin(a_l) * (radius * 0.72)),
                (cx + math.cos(a_m1) * radius, cy + math.sin(a_m1) * radius),
                (cx + math.cos(ang) * (radius * 0.78), cy + math.sin(ang) * (radius * 0.78)),
                (cx + math.cos(a_m2) * radius, cy + math.sin(a_m2) * radius),
                (cx + math.cos(a_r) * (radius * 0.72), cy + math.sin(a_r) * (radius * 0.72)),
            ]
            draw.polygon(pts, outline=gold, fill=(*LANTERN_AMBER, 24))
        # Delicate stamens
        for i in range(5):
            ang = math.radians(-54 + i * 72)
            draw.line(
                [(cx, cy), (cx + math.cos(ang) * (radius * 0.38), cy + math.sin(ang) * (radius * 0.38))],
                fill=soft_gold,
                width=1,
            )
        draw.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(*BRIGHT_HINOKI, 220))
    else:
        # Elegant fan-shaped Ginkgo biloba leaf with central cleft & radiating veins
        stem_base = (cx, cy + int(radius * 0.95))
        fan_origin = (cx, cy + int(radius * 0.25))
        draw.line([stem_base, fan_origin], fill=gold, width=2)

        pts: list[tuple[float, float]] = [fan_origin]
        # Left lobe arc
        for deg in range(-152, -96, 8):
            rad = math.radians(deg)
            pts.append((fan_origin[0] + math.cos(rad) * radius * 1.15, fan_origin[1] + math.sin(rad) * radius * 1.15))
        # Central ginkgo cleft
        pts.append((fan_origin[0], fan_origin[1] - radius * 0.72))
        # Right lobe arc
        for deg in range(-84, -26, 8):
            rad = math.radians(deg)
            pts.append((fan_origin[0] + math.cos(rad) * radius * 1.15, fan_origin[1] + math.sin(rad) * radius * 1.15))
        pts.append(fan_origin)
        draw.polygon(pts, outline=gold, fill=(*HINOKI_GOLD, 22))
        # Radiating veins
        for deg in (-136, -118, -104, -76, -62, -44):
            rad = math.radians(deg)
            draw.line(
                [fan_origin, (fan_origin[0] + math.cos(rad) * radius * 0.92, fan_origin[1] + math.sin(rad) * radius * 0.92)],
                fill=soft_gold,
                width=1,
            )


def add_drop_shadow(
    canvas: Image.Image,
    box: tuple[int, int, int, int],
    blur: int = 34,
    alpha: int = 195,
    offset: tuple[int, int] = (0, 14),
) -> Image.Image:
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    x0, y0, x1, y1 = box
    ox, oy = offset
    sd.rectangle([x0 + ox, y0 + oy, x1 + ox, y1 + oy], fill=(6, 6, 10, alpha))
    shadow = shadow.filter(ImageFilter.GaussianBlur(blur))
    return Image.alpha_composite(canvas, shadow)


def draw_nested_woodblock_frame(
    canvas: Image.Image,
    art_img: Image.Image,
    art_x0: int,
    art_y0: int,
) -> tuple[Image.Image, tuple[int, int, int, int]]:
    """Mount art_img inside a nested weathered-timber, Hinoki Gold, & Kumiko architectural frame."""
    aw, ah = art_img.size
    art_x1 = art_x0 + aw
    art_y1 = art_y0 + ah

    # Frame layer widths
    inlay_pad = 12       # Dark silk mat between art and gold inlay
    mat_pad = 30         # Inner charred cedar mat
    timber_pad = 50      # Outer weathered timber housing

    outer_box = (art_x0 - timber_pad, art_y0 - timber_pad, art_x1 + timber_pad, art_y1 + timber_pad)
    mat_box = (art_x0 - mat_pad, art_y0 - mat_pad, art_x1 + mat_pad, art_y1 + mat_pad)
    inlay_box = (art_x0 - inlay_pad, art_y0 - inlay_pad, art_x1 + inlay_pad, art_y1 + inlay_pad)

    canvas = add_drop_shadow(canvas, outer_box, blur=38, alpha=205, offset=(0, 16))

    ov = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    ox0, oy0, ox1, oy1 = outer_box
    # Outer weathered timber frame with subtle carved bevel
    d.rectangle([ox0, oy0, ox1, oy1], fill=(*TIMBER_FRAME, 255))
    # Subtle wood bevel highlight (top/left) & deep shadow (bottom/right)
    d.line([(ox0 + 1, oy0 + 1), (ox1 - 1, oy0 + 1)], fill=(*TIMBER_LIGHT, 155), width=2)
    d.line([(ox0 + 1, oy0 + 1), (ox0 + 1, oy1 - 1)], fill=(*TIMBER_LIGHT, 115), width=2)
    d.line([(ox0 + 1, oy1 - 1), (ox1 - 1, oy1 - 1)], fill=(8, 8, 12, 235), width=2)
    d.line([(ox1 - 1, oy0 + 1), (ox1 - 1, oy1 - 1)], fill=(8, 8, 12, 225), width=2)
    d.rectangle([ox0, oy0, ox1, oy1], outline=(*CEDAR_BARK, 125), width=1)

    # Outer fine Hinoki Gold border nestled inside timber
    d.rectangle([ox0 + 8, oy0 + 8, ox1 - 8, oy1 - 8], outline=(*HINOKI_GOLD, 165), width=1)

    # Inner recessed dark cedar mat
    mx0, my0, mx1, my1 = mat_box
    d.rectangle([mx0, my0, mx1, my1], fill=(*DARK_SURFACE, 255))
    d.rectangle([mx0, my0, mx1, my1], outline=(10, 10, 14, 240), width=2)

    # Fine internal Hinoki Gold inlay line framing the artwork
    ix0, iy0, ix1, iy1 = inlay_box
    d.rectangle([ix0, iy0, ix1, iy1], outline=(*HINOKI_GOLD, 210), width=2)
    d.rectangle([ix0 - 4, iy0 - 4, ix1 + 4, iy1 + 4], outline=(*CEDAR_BARK, 110), width=1)

    # Recessed thin shadow around the exact photo edge
    d.rectangle([art_x0 - 2, art_y0 - 2, art_x1 + 1, art_y1 + 1], fill=(*KYOTO_MIDNIGHT, 255))

    canvas = Image.alpha_composite(canvas, ov)
    canvas.paste(art_img, (art_x0, art_y0))

    # Crisp 1px gold inner lip & Kumiko corner flourishes on top
    top = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    td = ImageDraw.Draw(top)
    td.rectangle([art_x0 - 1, art_y0 - 1, art_x1, art_y1], outline=(*HINOKI_GOLD, 92), width=1)

    # 4 Kumiko wooden joinery corner flourishes outside the outer timber bezel
    kp = 14
    draw_kumiko_corner(td, ox0 - kp, oy0 - kp, +1, +1, arm=48)
    draw_kumiko_corner(td, ox1 + kp, oy0 - kp, -1, +1, arm=48)
    draw_kumiko_corner(td, ox0 - kp, oy1 + kp, +1, -1, arm=48)
    draw_kumiko_corner(td, ox1 + kp, oy1 + kp, -1, -1, arm=48)

    canvas = Image.alpha_composite(canvas, top)
    return canvas, outer_box


# ---------------------------------------------------------------------------
# 4. Master Builders: Offset Architectural Framed & Centered Kakemono Scroll
# ---------------------------------------------------------------------------

def fit_zero_crop(img: Image.Image, max_w: int, max_h: int) -> Image.Image:
    """Scale image preserving exact aspect ratio (0% cropping)."""
    sw, sh = img.size
    scale = min(max_w / sw, max_h / sh)
    nw = int(round(sw * scale))
    nh = int(round(sh * scale))
    return img.resize((nw, nh), Image.Resampling.LANCZOS)


def build_offset_wallpaper(
    source_dir: Path,
    out_path: Path,
    scene: SceneSpec,
    plate_num: int,
    total_plates: int,
    artwork_left: bool,
    edition: str,
    fonts: FontBank,
) -> None:
    """Build an offset architectural woodblock & shoji framed wallpaper (2880x1800 @ 400 DPI)."""
    seed = 700 + plate_num * 37 + (0 if edition == "serenity" else 500)
    warm_center = (0.34 if artwork_left else 0.66, 0.50)
    canvas = make_shousugiban_canvas(seed=seed, warm_center=warm_center)

    # Load, resize cleanly (0% crop), and apply unified Japanese Serenity woodblock grading
    raw = Image.open(source_dir / scene.filename).convert("RGB")
    # Target ~65% canvas footprint including the 50px architectural frame (inner art up to 1710x1200)
    art_resized = fit_zero_crop(raw, max_w=1710, max_h=1200)
    art_graded = stylize_japanese_serenity(art_resized, mood=scene.scene_mood, seed=seed + 13, edition=edition)

    aw, ah = art_graded.size
    timber_pad = 50
    panel_w = aw + timber_pad * 2  # ~1810px (~63% of 2880px)
    art_y0 = (HEIGHT - ah) // 2
    if artwork_left:
        outer_x0 = 112
        art_x0 = outer_x0 + timber_pad
    else:
        outer_x1 = WIDTH - 112
        art_x0 = outer_x1 - timber_pad - aw

    canvas, outer_box = draw_nested_woodblock_frame(canvas, art_graded, art_x0, art_y0)

    # Build Offset Typography & Seal Block (35% column opposite the artwork)
    hud = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hud)

    # Subtle outer architectural hairline border (inset 64px so outer 52px stays exact #12131a)
    border_box = (64, 64, WIDTH - 64, HEIGHT - 64)
    hd.rectangle(border_box, outline=(*CEDAR_BARK, 72), width=1)

    if artwork_left:
        col_x0 = outer_box[2] + 56
        col_x1 = WIDTH - 108
    else:
        col_x0 = 108
        col_x1 = outer_box[0] - 56
    col_cx = (col_x0 + col_x1) // 2
    col_w = col_x1 - col_x0

    # Vertical shoji-style subtle hairline separating artwork column and typography column
    sep_x = (outer_box[2] + 28) if artwork_left else (outer_box[0] - 28)
    hd.line([(sep_x, 175), (sep_x, HEIGHT - 175)], fill=(*CEDAR_BARK, 82), width=1)
    hd.ellipse([sep_x - 3, HEIGHT // 2 - 3, sep_x + 3, HEIGHT // 2 + 3], fill=(*HINOKI_GOLD, 160))

    # Top archival plate tag & Kanji location header
    f_jp_tag = fonts.get("jp_semibold", 26)
    f_jp_xs = fonts.get("jp_reg", 15)
    f_mono_sm = fonts.get("mono_reg", 17)
    f_mono_xs = fonts.get("mono_reg", 15)
    f_serif_brand = fonts.get("serif_display", 54)
    f_sans_sub = fonts.get("sans_med", 18)
    f_sans_micro = fonts.get("sans_med", 14)

    # Top corner plate index
    top_y = 128
    edition_label = "SERENITY EDITION" if edition == "serenity" else "SUMI-E NOCTURNE"
    draw_tracked_text(
        hd,
        (col_cx, top_y),
        f"PLATE {plate_num:02d} / {total_plates:02d}  •  {edition_label}",
        f_mono_xs,
        (*SLATE_MUTED, 195),
        tracking=2.4,
        align="center",
    )

    # Traditional kanji location tag (e.g. "東山  //  HIGASHIYAMA")
    loc_y = 190
    kanji_w = hd.textlength(scene.kanji, font=f_jp_tag)
    slash_txt = f"  //  {scene.location_short}"
    slash_w, _ = measure_tracked(f_mono_sm, slash_txt, 2.6)
    tot_loc_w = kanji_w + slash_w
    loc_x = col_cx - tot_loc_w / 2.0
    hd.text((loc_x, loc_y - 5), scene.kanji, font=f_jp_tag, fill=(*HINOKI_GOLD, 235))
    draw_tracked_text(
        hd,
        (loc_x + kanji_w, loc_y + 3),
        slash_txt,
        f_mono_sm,
        (*WASHI_WHITE, 210),
        tracking=2.6,
        align="left",
    )

    # Thin gold rule under location tag
    hd.line([(col_cx - 120, loc_y + 42), (col_cx + 120, loc_y + 42)], fill=(*CEDAR_BARK, 130), width=1)

    # Large hand-brushed vertical Japanese kanji calligraphy: "平和"
    f_kanji_hero = fonts.get("jp_bold", 218)
    kanji_img = render_brushed_kanji("平和", f_kanji_hero, WASHI_WHITE, seed=seed + 99, line_gap=24)
    kx = col_cx - kanji_img.width // 2 - 14
    ky = 290
    hud.alpha_composite(kanji_img, (kx, ky))

    # Authentic square vermilion red Hanko signature stamp (判子) reading "平和"
    stamp_size = 86
    hanko_img = render_hanko_stamp(stamp_size, fonts.jp_bold, seed=seed + 211)
    hx = kx + kanji_img.width - 28
    hy = ky + kanji_img.height - stamp_size - 26
    hud.alpha_composite(hanko_img, (hx, hy))

    # Subtle vertical gold accent stroke flanking left of calligraphy
    vline_x = kx - 22
    hd.line([(vline_x, ky + 44), (vline_x, ky + kanji_img.height - 44)], fill=(*HINOKI_GOLD, 95), width=1)
    hd.ellipse([vline_x - 2, ky + 40, vline_x + 2, ky + 44], fill=(*HINOKI_GOLD, 185))
    hd.ellipse([vline_x - 2, ky + kanji_img.height - 44, vline_x + 2, ky + kanji_img.height - 40], fill=(*HINOKI_GOLD, 185))

    # Typography block below calligraphy
    brand_y = ky + kanji_img.height + 54
    draw_tracked_text(
        hd,
        (col_cx, brand_y),
        "HEIWA",
        f_serif_brand,
        (*PURE_WASHI, 248),
        tracking=18.0,
        align="center",
    )

    # Fine Hinoki Gold rule with centered diamond joinery pip
    rule_y = brand_y + 84
    rule_half = min(210, int(col_w * 0.34))
    hd.line([(col_cx - rule_half, rule_y), (col_cx - 12, rule_y)], fill=(*HINOKI_GOLD, 215), width=2)
    hd.line([(col_cx + 12, rule_y), (col_cx + rule_half, rule_y)], fill=(*HINOKI_GOLD, 215), width=2)
    hd.polygon(
        [(col_cx, rule_y - 5), (col_cx + 5, rule_y), (col_cx, rule_y + 5), (col_cx - 5, rule_y)],
        fill=(*LANTERN_AMBER, 235),
    )

    # Location subtitle: SERENITY // [LOCATION • JAPAN]
    draw_tracked_text(
        hd,
        (col_cx, rule_y + 28),
        f"SERENITY  //  {scene.location_full} • JAPAN",
        f_sans_sub,
        (*BRIGHT_HINOKI, 232),
        tracking=2.8,
        align="center",
    )

    # Theme descriptor
    draw_tracked_text(
        hd,
        (col_cx, rule_y + 68),
        THEME_SUBTITLE,
        f_sans_micro,
        (*WASHI_DIM, 205),
        tracking=3.0,
        align="center",
    )

    # Subtle Ginkgo / Sakura botanical motif
    motif_y = rule_y + 148
    draw_botanical_motif(hd, col_cx, motif_y, motif=scene.motif, radius=24)
    hd.line([(col_cx - 98, motif_y), (col_cx - 42, motif_y)], fill=(*CEDAR_BARK, 115), width=1)
    hd.line([(col_cx + 42, motif_y), (col_cx + 98, motif_y)], fill=(*CEDAR_BARK, 115), width=1)

    # Geographic coordinates micro-text
    draw_tracked_text(
        hd,
        (col_cx, motif_y + 46),
        scene.coords,
        f_mono_xs,
        (*WASHI_DIM, 200),
        tracking=2.2,
        align="center",
    )

    # Bottom corner attribution: "built by TECHAERIS"
    attr_x = (WIDTH - 108) if artwork_left else 108
    attr_align = "right" if artwork_left else "left"
    draw_tracked_text(
        hd,
        (attr_x, HEIGHT - 122),
        BUILT_BY_TEXT,
        f_mono_xs,
        (*WASHI_DIM, 195),
        tracking=2.8,
        align=attr_align,
    )

    # Subtle opposite bottom corner plate caption under the artwork (using CJK font for 平和)
    cap_rest = f"  •  {scene.location_short}  •  {scene.coords}"
    cap_y = outer_box[3] + 28
    jp_w = hd.textlength("平和", font=f_jp_xs)
    rest_w, _ = measure_tracked(f_mono_xs, cap_rest, 2.0)
    if artwork_left:
        cx0 = float(outer_box[0])
    else:
        cx0 = float(outer_box[2]) - (jp_w + rest_w)
    hd.text((cx0, cap_y - 2), "平和", font=f_jp_xs, fill=(*HINOKI_GOLD, 165))
    draw_tracked_text(
        hd,
        (cx0 + jp_w, cap_y),
        cap_rest,
        f_mono_xs,
        (*SLATE_MUTED, 195),
        tracking=2.0,
        align="left",
    )

    final = Image.alpha_composite(canvas, hud).convert("RGB")
    final.save(out_path, format="PNG", dpi=DPI, compress_level=6)


def build_kakemono_wallpaper(
    source_dir: Path,
    out_path: Path,
    scene: SceneSpec,
    idx: int,
    total: int,
    fonts: FontBank,
) -> None:
    """Build Full-Width Centered Framed 'Kakemono / Scroll' variant (2880x1800 @ 400 DPI, 0% crop)."""
    seed = 1500 + idx * 41
    canvas = make_shousugiban_canvas(seed=seed, warm_center=(0.50, 0.49))

    raw = Image.open(source_dir / scene.filename).convert("RGB")
    # Generous full-width centered scroll panel (0% crop)
    art_resized = fit_zero_crop(raw, max_w=2160, max_h=1260)
    art_graded = stylize_japanese_serenity(art_resized, mood=scene.scene_mood, seed=seed + 19, edition="serenity")

    aw, ah = art_graded.size
    art_x0 = (WIDTH - aw) // 2
    art_y0 = (HEIGHT - ah) // 2 - 4

    # Kakemono silk-brocade scroll backing extending gracefully beyond the woodblock frame & Kumiko corners
    scroll_pad_x = 104
    scroll_pad_y = 80
    sx0 = art_x0 - scroll_pad_x
    sy0 = art_y0 - scroll_pad_y
    sx1 = art_x0 + aw + scroll_pad_x
    sy1 = art_y0 + ah + scroll_pad_y

    scroll_ov = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    sd = ImageDraw.Draw(scroll_ov)
    # Brocade mounting panel
    sd.rectangle([sx0, sy0, sx1, sy1], fill=(23, 22, 28, 245), outline=(*CEDAR_BARK, 145), width=1)
    # Ichimonji (一文字) fine Hinoki Gold horizontal scroll bands top & bottom
    sd.line([(sx0 + 18, sy0 + 11), (sx1 - 18, sy0 + 11)], fill=(*HINOKI_GOLD, 165), width=2)
    sd.line([(sx0 + 18, sy1 - 11), (sx1 - 18, sy1 - 11)], fill=(*HINOKI_GOLD, 165), width=2)

    # Turned dark cedar scroll roller rods (jiku / 軸) with Hinoki Gold end caps (jikusaki)
    rod_ext = 46
    for ry in (sy0 - 8, sy1 + 8):
        sd.rectangle([sx0 - rod_ext, ry - 6, sx1 + rod_ext, ry + 6], fill=(*DARK_CEDAR, 255), outline=(*TIMBER_LIGHT, 150), width=1)
        sd.line([(sx0 - rod_ext + 2, ry - 3), (sx1 + rod_ext - 2, ry - 3)], fill=(*TIMBER_LIGHT, 120), width=1)
        # Left & right Hinoki gold jikusaki caps
        sd.rectangle([sx0 - rod_ext - 16, ry - 8, sx0 - rod_ext, ry + 8], fill=(*HINOKI_GOLD, 235), outline=(*CEDAR_BARK, 220), width=1)
        sd.rectangle([sx1 + rod_ext, ry - 8, sx1 + rod_ext + 16, ry + 8], fill=(*HINOKI_GOLD, 235), outline=(*CEDAR_BARK, 220), width=1)

    canvas = add_drop_shadow(canvas, (sx0, sy0, sx1, sy1), blur=36, alpha=190, offset=(0, 14))
    canvas = Image.alpha_composite(canvas, scroll_ov)

    # Mount nested inner frame + artwork
    canvas, outer_box = draw_nested_woodblock_frame(canvas, art_graded, art_x0, art_y0)

    # Quiet top & bottom Kakemono colophon typography
    hud = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hud)

    # Outer quiet border inset 64px (outer 52px stays exact #12131a)
    hd.rectangle([64, 64, WIDTH - 64, HEIGHT - 64], outline=(*CEDAR_BARK, 68), width=1)

    f_jp_sm = fonts.get("jp_semibold", 24)
    f_serif_sm = fonts.get("serif_display", 28)
    f_mono_sm = fonts.get("mono_reg", 17)
    f_mono_xs = fonts.get("mono_reg", 15)

    # Top scroll header
    top_y = sy0 - 58
    kanji_w = hd.textlength(scene.kanji, font=f_jp_sm)
    hd.text((sx0, top_y - 4), scene.kanji, font=f_jp_sm, fill=(*HINOKI_GOLD, 230))
    draw_tracked_text(
        hd,
        (sx0 + kanji_w, top_y + 4),
        f"  //  SERENITY  •  {scene.location_full}",
        f_mono_sm,
        (*WASHI_WHITE, 200),
        tracking=2.6,
    )
    draw_tracked_text(
        hd,
        (sx1, top_y + 4),
        f"KAKEMONO {idx:02d} / {total:02d}  •  {scene.coords}",
        f_mono_sm,
        (*SLATE_MUTED, 210),
        tracking=2.2,
        align="right",
    )

    # Bottom scroll colophon
    bot_y = sy1 + 36
    # Small authentic vermilion Hanko seal beside HEIWA brand
    hanko_sm = render_hanko_stamp(50, fonts.jp_bold, seed=seed + 303)
    hud.alpha_composite(hanko_sm, (sx0, bot_y - 4))
    w1 = draw_tracked_text(hd, (sx0 + 68, bot_y + 2), "HEIWA", f_serif_sm, (*PURE_WASHI, 244), tracking=10.0)
    hd.text((sx0 + 68 + w1 + 18, bot_y + 4), "平和", font=f_jp_sm, fill=(*HINOKI_GOLD, 228))

    # Centered subtle botanical motif
    draw_botanical_motif(hd, WIDTH // 2, bot_y + 18, motif=scene.motif, radius=16)

    # Right colophon attribution
    draw_tracked_text(
        hd,
        (sx1, bot_y + 2),
        THEME_SUBTITLE,
        f_mono_xs,
        (*WASHI_DIM, 205),
        tracking=2.4,
        align="right",
    )
    draw_tracked_text(
        hd,
        (sx1, bot_y + 28),
        BUILT_BY_TEXT,
        f_mono_xs,
        (*SLATE_MUTED, 215),
        tracking=2.8,
        align="right",
    )

    final = Image.alpha_composite(canvas, hud).convert("RGB")
    final.save(out_path, format="PNG", dpi=DPI, compress_level=6)


def _render_job(job: tuple) -> str:
    kind = job[0]
    fonts = FontBank()
    if kind == "offset":
        _, source_dir, out_path, scene, plate_num, total_plates, artwork_left, edition = job
        build_offset_wallpaper(source_dir, out_path, scene, plate_num, total_plates, artwork_left, edition, fonts)
        return out_path.name
    if kind == "kakemono":
        _, source_dir, out_path, scene, idx, total = job
        build_kakemono_wallpaper(source_dir, out_path, scene, idx, total, fonts)
        return out_path.name
    raise ValueError(f"Unknown job kind: {kind}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate HEIWA (平和) 2880x1800 @ 400 DPI wallpapers.")
    parser.add_argument(
        "--source-dir",
        type=Path,
        default=Path.home() / "Pictures" / "heiwa theme",
        help="Directory containing curated source Japan photographs",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("backgrounds"),
        help="Destination directory for rendered master wallpapers",
    )
    parser.add_argument(
        "--sample-only",
        action="store_true",
        help="Only generate 3 representative preview wallpapers for visual verification",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=4,
        help="Parallel worker processes",
    )
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    jobs: list[tuple] = []

    if args.sample_only:
        # 1. Night hero offset-left (Higashiyama)
        jobs.append(("offset", args.source_dir, args.output_dir / "heiwa_01_higashiyama_left.png", SCENES[0], 1, 20, True, "serenity"))
        # 2. Bright daylight offset-right (Mt. Fuji & Chureito)
        jobs.append(("offset", args.source_dir, args.output_dir / "heiwa_06_chureito_fuji_right.png", SCENES[5], 6, 20, False, "serenity"))
        # 3. Centered Kakemono scroll (Momiji Garden)
        jobs.append(("kakemono", args.source_dir, args.output_dir / "heiwa_kakemono_04_momiji_garden.png", SCENES[3], 4, 10))
    else:
        # 1..10: Serenity Woodblock Edition (odd = Left, even = Right)
        for i, scene in enumerate(SCENES, start=1):
            art_left = (i % 2 == 1)
            side = "left" if art_left else "right"
            out = args.output_dir / f"heiwa_{i:02d}_{scene.slug}_{side}.png"
            jobs.append(("offset", args.source_dir, out, scene, i, 20, art_left, "serenity"))

        # 11..20: Sumi-e Nocturne Edition (pair-swapped so odd = Left, even = Right AND every scene gets both orientations)
        swapped_scenes: list[SceneSpec] = []
        for k in range(0, len(SCENES), 2):
            if k + 1 < len(SCENES):
                swapped_scenes.extend([SCENES[k + 1], SCENES[k]])
            else:
                swapped_scenes.append(SCENES[k])
        for j, scene in enumerate(swapped_scenes, start=1):
            plate = 10 + j
            art_left = (plate % 2 == 1)  # Strictly Left on odd, Right on even
            side = "left" if art_left else "right"
            out = args.output_dir / f"heiwa_{plate:02d}_{scene.slug}_sumie_{side}.png"
            jobs.append(("offset", args.source_dir, out, scene, plate, 20, art_left, "sumie"))

        # 10 Full-Width Centered Kakemono / Scroll Variants
        for i, scene in enumerate(SCENES, start=1):
            out = args.output_dir / f"heiwa_kakemono_{i:02d}_{scene.slug}.png"
            jobs.append(("kakemono", args.source_dir, out, scene, i, len(SCENES)))

    print(f"Rendering {len(jobs)} HEIWA master wallpapers (2880x1800 @ 400 DPI) with {args.workers} workers...")
    with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as pool:
        for idx, name in enumerate(pool.map(_render_job, jobs), start=1):
            print(f"  [{idx:02d}/{len(jobs):02d}] {name}", flush=True)

    print("Done.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
