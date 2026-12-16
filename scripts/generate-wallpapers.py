#!/usr/bin/env python3
"""Generate all 28 high-DPI (2880x1800 @ 400 DPI) Space Explorer wallpapers.

Produces zero-crop, 16:10 master wallpapers from the 7 panoramic 4-panel
source sets inspired by Dogan Ural's "Latent Space Explorer" series:
  - 7x 4-Pane Observatory Viewports   (space_explorer_viewport_01..07.png)
  - 7x Seamless Borderless Panoramas  (space_explorer_panorama_01..07.png)
  - 14x Asymmetric Featured Hero Cards (space_explorer_panel_01..14.png)

Usage:
  uv run --with pillow --with numpy python3 scripts/generate-wallpapers.py \
      --source-dir "/path/to/Latent Space Explorer Theme" \
      --output-dir backgrounds
"""

from __future__ import annotations

import argparse
import concurrent.futures
import math
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

WIDTH = 2880
HEIGHT = 1800
DPI = (400, 400)

# Deep Cosmic Void & Cherenkov Cyan Palette
VOID_BG = (11, 14, 20)          # #0b0e14
DARK_BG = (16, 21, 31)          # #10151f
HULL_SLATE = (20, 25, 35)       # #141923
DARK_HULL = (30, 41, 59)        # #1e293b
ORBITAL_INDIGO = (30, 58, 95)   # #1e3a5f
TELEMETRY_SLATE = (100, 116, 139)  # #64748b
HULL_SILVER = (148, 163, 184)   # #94a3b8
BRIGHT_SILVER = (203, 213, 225) # #cbd5e1
STARLIGHT = (226, 232, 240)     # #e2e8f0
ZENITH = (248, 250, 252)        # #f8fafc
CHERENKOV = (76, 201, 240)      # #4cc9f0
AURORA = (114, 239, 221)        # #72efdd
COBALT = (58, 134, 255)         # #3a86ff
NEBULA = (155, 93, 229)         # #9b5de5
CRIMSON = (230, 57, 70)         # #e63946

CREDIT_TEXT = "Inspired by artwork from Dogan Ural"
BUILT_BY_TEXT = "built by TECHAERIS"

SECTORS = [
    ("Set1", 1, "ORBITAL COLONNADE", "RA 18h 42m  •  DEC -24° 11'"),
    ("Set2", 2, "SINGULARITY VORTEX", "RA 05h 34m  •  DEC +22° 01'"),
    ("set3", 3, "WORMHOLE HORIZON", "RA 21h 19m  •  DEC +45° 08'"),
    ("Set4", 4, "GALACTIC SPIRAL", "RA 00h 42m  •  DEC +41° 16'"),
    ("Set5", 5, "RELATIVISTIC STREAM", "RA 12h 56m  •  DEC +27° 58'"),
    ("Set6", 6, "ACCRETION FUNNEL", "RA 17h 45m  •  DEC -29° 00'"),
    ("Set7", 7, "SINGULARITY BEACON", "RA 08h 11m  •  DEC -47° 20'"),
]

# 2 most striking vertical slices per set (14 total).
# Odd index (1, 3, ...) = Artwork-Left / Typography-Right
# Even index (2, 4, ...) = Artwork-Right / Typography-Left
HERO_PANELS = [
    ("Set1", 1, 2, "ORBITAL COLONNADE", "LONE OBSERVER  •  RING STRUCTURE"),
    ("Set1", 1, 1, "RING ASCENSION", "LIGHT CURTAIN  •  UPPER COLONNADE"),
    ("Set2", 2, 1, "EVENT HORIZON", "LONE OBSERVER  •  PLASMA RIBBON"),
    ("Set2", 2, 3, "GRAVITY WELL", "SINGULARITY CORE  •  ACCRETION FUNNEL"),
    ("set3", 3, 1, "ACCRETION PLANE", "LONE OBSERVER  •  RELATIVISTIC DISC"),
    ("set3", 3, 3, "WORMHOLE ARC", "INCANDESCENT BEND  •  ORBITAL RING"),
    ("Set4", 4, 1, "ALPINE OBSERVATORY", "RIDGE SILHOUETTE  •  SPIRAL ARMS"),
    ("Set4", 4, 2, "GALACTIC VORTEX", "SPIRAL EYE  •  CHERENKOV HORIZON"),
    ("Set5", 5, 2, "PHOTON CREST", "LONE OBSERVER  •  LIGHT WAVE"),
    ("Set5", 5, 3, "PLASMA RIVER", "S-CURVE STREAM  •  DEEP STARFIELD"),
    ("Set6", 6, 1, "STARLIGHT CASCADE", "LONE OBSERVER  •  FILAMENT WALL"),
    ("Set6", 6, 4, "ORBITAL CREST", "CONCENTRIC RING  •  SOLAR CORONA"),
    ("Set7", 7, 2, "WARP CORRIDOR", "LIGHT HIGHWAY  •  RELATIVISTIC ARC"),
    ("Set7", 7, 3, "SINGULARITY BEACON", "DISTANT STAR  •  VOID TRAJECTORY"),
]


def resolve_font_path(candidates: list[str], fallback_pattern: str) -> str:
    """Resolve an installed font file via fc-match without hardcoding user paths."""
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
    try:
        out = subprocess.check_output(
            ["fc-match", "-f", "%{file}", fallback_pattern],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
        if out and Path(out).is_file():
            return out
    except Exception:
        pass
    raise RuntimeError(f"Could not resolve font for {candidates}")


class FontBank:
    def __init__(self) -> None:
        self.sans_bold = resolve_font_path(
            ["Montserrat:weight=bold", "Century Gothic:weight=bold", "Adwaita Sans:weight=bold", "Liberation Sans:weight=bold"],
            "sans:bold",
        )
        self.sans_med = resolve_font_path(
            ["Montserrat:weight=medium", "Century Gothic:weight=regular", "Adwaita Sans:weight=regular", "Liberation Sans:weight=regular"],
            "sans",
        )
        self.sans_reg = resolve_font_path(
            ["Montserrat:weight=regular", "Century Gothic:weight=regular", "Adwaita Sans:weight=regular", "Liberation Sans:weight=regular"],
            "sans",
        )
        self.mono_bold = resolve_font_path(
            ["JetBrainsMono Nerd Font:weight=bold", "Adwaita Mono:weight=bold", "Liberation Mono:weight=bold"],
            "monospace:bold",
        )
        self.mono_reg = resolve_font_path(
            ["JetBrainsMono Nerd Font:weight=regular", "Adwaita Mono:weight=regular", "Liberation Mono:weight=regular"],
            "monospace",
        )
        self._cache: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}

    def get(self, kind: str, size: int) -> ImageFont.FreeTypeFont:
        key = (kind, size)
        if key not in self._cache:
            path = getattr(self, kind)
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


def make_cosmic_canvas(seed: int, glow_center: tuple[float, float] = (0.5, 0.5)) -> Image.Image:
    """Create a rich Deep Cosmic Void (#0b0e14) canvas whose outer edges stay exact #0b0e14."""
    rng = np.random.default_rng(seed)

    yy, xx = np.mgrid[0:HEIGHT, 0:WIDTH].astype(np.float32)
    nx = (xx / WIDTH) - glow_center[0]
    ny = (yy / HEIGHT) - glow_center[1]
    dist = np.sqrt((nx * 1.15) ** 2 + (ny * 1.45) ** 2)

    # Smooth inner nebula lift that falls cleanly to 0 before the outer 60px border
    # so edge-blending multi-monitor adaptation sees uniform #0b0e14 at all edges.
    glow = np.clip(1.0 - dist / 0.62, 0.0, 1.0) ** 2.4
    edge_x = np.minimum(xx, WIDTH - 1 - xx)
    edge_y = np.minimum(yy, HEIGHT - 1 - yy)
    edge_mask = np.clip(np.minimum(edge_x, edge_y) / 56.0, 0.0, 1.0)
    glow *= edge_mask

    # Subtle micro-grain inside the frame for anti-banding depth
    grain = (rng.normal(0.0, 1.1, size=(HEIGHT, WIDTH)).astype(np.float32)) * edge_mask

    r = np.clip(VOID_BG[0] + glow * 8.0 + grain * 0.65, 0, 255)
    g = np.clip(VOID_BG[1] + glow * 15.0 + grain * 0.75, 0, 255)
    b = np.clip(VOID_BG[2] + glow * 26.0 + grain * 0.90, 0, 255)

    arr = np.stack([r, g, b], axis=-1).astype(np.uint8)
    img = Image.fromarray(arr, mode="RGB").convert("RGBA")

    # Faint precision background starfield specks (kept well inside the outer border)
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    n_stars = 95
    sx = rng.integers(80, WIDTH - 80, size=n_stars)
    sy = rng.integers(80, HEIGHT - 80, size=n_stars)
    sa = rng.integers(14, 52, size=n_stars)
    for x0, y0, alpha in zip(sx, sy, sa):
        col = CHERENKOV if (int(x0) % 7 == 0) else STARLIGHT
        od.point((int(x0), int(y0)), fill=(col[0], col[1], col[2], int(alpha)))
    img = Image.alpha_composite(img, overlay)
    return img


def draw_corner_brackets(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    arm: int = 24,
    thickness: int = 2,
    color: tuple[int, int, int, int] = (*CHERENKOV, 200),
) -> None:
    x0, y0, x1, y1 = box
    # Top-left
    draw.rectangle([x0, y0, x0 + arm, y0 + thickness - 1], fill=color)
    draw.rectangle([x0, y0, x0 + thickness - 1, y0 + arm], fill=color)
    # Top-right
    draw.rectangle([x1 - arm, y0, x1, y0 + thickness - 1], fill=color)
    draw.rectangle([x1 - thickness + 1, y0, x1, y0 + arm], fill=color)
    # Bottom-left
    draw.rectangle([x0, y1 - thickness + 1, x0 + arm, y1], fill=color)
    draw.rectangle([x0, y1 - arm, x0 + thickness - 1, y1], fill=color)
    # Bottom-right
    draw.rectangle([x1 - arm, y1 - thickness + 1, x1, y1], fill=color)
    draw.rectangle([x1 - thickness + 1, y1 - arm, x1, y1], fill=color)


def draw_astrolabe_emblem(
    draw: ImageDraw.ImageDraw,
    cx: int,
    cy: int,
    radius: int,
    cyan_alpha: int = 210,
    silver_alpha: int = 120,
) -> None:
    """Draw a crisp geometric orbital astrolabe vector mark."""
    cyan = (*CHERENKOV, cyan_alpha)
    silver = (*HULL_SILVER, silver_alpha)
    # Outer orbital ring
    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], outline=silver, width=1)
    # Inner inclined ring (ellipse)
    rx = int(radius * 0.92)
    ry = int(radius * 0.42)
    draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=cyan, width=2)
    # Crosshair axes
    ext = int(radius * 1.28)
    draw.line([(cx - ext, cy), (cx - radius + 4, cy)], fill=silver, width=1)
    draw.line([(cx + radius - 4, cy), (cx + ext, cy)], fill=silver, width=1)
    draw.line([(cx, cy - ext), (cx, cy - radius + 4)], fill=silver, width=1)
    draw.line([(cx, cy + radius - 4), (cx, cy + ext)], fill=silver, width=1)
    # Central core diamond
    r_core = max(3, radius // 6)
    draw.polygon(
        [(cx, cy - r_core), (cx + r_core, cy), (cx, cy + r_core), (cx - r_core, cy)],
        fill=(*AURORA, 235),
    )
    # Small orbital node on ring
    nx = int(cx + radius * math.cos(math.radians(-35)))
    ny = int(cy + radius * math.sin(math.radians(-35)))
    draw.ellipse([nx - 3, ny - 3, nx + 3, ny + 3], fill=(*CHERENKOV, 240))


def add_drop_shadow(
    canvas: Image.Image,
    box: tuple[int, int, int, int],
    blur: int = 28,
    alpha: int = 165,
    offset: tuple[int, int] = (0, 12),
) -> Image.Image:
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    x0, y0, x1, y1 = box
    ox, oy = offset
    sd.rectangle([x0 + ox, y0 + oy, x1 + ox, y1 + oy], fill=(3, 5, 9, alpha))
    shadow = shadow.filter(ImageFilter.GaussianBlur(blur))
    return Image.alpha_composite(canvas, shadow)


def load_panel(source_dir: Path, folder: str, panel_idx: int) -> Image.Image:
    p = source_dir / folder / f"{panel_idx}.jpeg"
    if not p.is_file():
        raise FileNotFoundError(f"Missing source panel: {p}")
    return Image.open(p).convert("RGB")


def build_viewport(
    source_dir: Path,
    out_path: Path,
    folder: str,
    sector_num: int,
    sector_name: str,
    coords: str,
    fonts: FontBank,
) -> None:
    """Build 4-Pane Observatory Viewport (2880x1800 @ 400 DPI, zero cropping)."""
    canvas = make_cosmic_canvas(seed=100 + sector_num, glow_center=(0.5, 0.49))

    # Exact uncropped 1:2 pane geometry: 4 * 636 + 3 * 18 = 2598 width, 1272 height
    pane_w, pane_h = 636, 1272
    mullion_w = 18
    inner_w = 4 * pane_w + 3 * mullion_w  # 2598
    inner_x0 = (WIDTH - inner_w) // 2     # 141
    inner_y0 = 254
    inner_x1 = inner_x0 + inner_w
    inner_y1 = inner_y0 + pane_h          # 1526

    # Machined outer Hull Slate viewport bezel housing
    bezel_pad = 24
    bezel_box = (inner_x0 - bezel_pad, inner_y0 - bezel_pad, inner_x1 + bezel_pad, inner_y1 + bezel_pad)
    canvas = add_drop_shadow(canvas, bezel_box, blur=32, alpha=185, offset=(0, 14))

    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    # Outer bezel metallic housing
    bx0, by0, bx1, by1 = bezel_box
    draw.rectangle([bx0, by0, bx1, by1], fill=(*HULL_SLATE, 255))
    # Subtle top/bottom machined highlight & recess
    draw.line([(bx0 + 1, by0 + 1), (bx1 - 1, by0 + 1)], fill=(*HULL_SILVER, 64), width=1)
    draw.line([(bx0 + 1, by1 - 1), (bx1 - 1, by1 - 1)], fill=(5, 7, 11, 220), width=1)
    draw.rectangle([bx0, by0, bx1, by1], outline=(*DARK_HULL, 255), width=2)

    # Recessed dark trough around the 4 panes
    draw.rectangle([inner_x0 - 4, inner_y0 - 4, inner_x1 + 4, inner_y1 + 4], fill=(*VOID_BG, 255))

    # Composite overlay before pasting crisp uncropped panels
    canvas = Image.alpha_composite(canvas, overlay)

    # Paste 4 uncropped panes in order 1 -> 2 -> 3 -> 4
    for idx in range(4):
        panel = load_panel(source_dir, folder, idx + 1)
        resized = panel.resize((pane_w, pane_h), Image.Resampling.LANCZOS)
        px = inner_x0 + idx * (pane_w + mullion_w)
        canvas.paste(resized, (px, inner_y0))

    # Draw machined mullions, cyan/silver inner bevels, corner brackets & instrument typography
    hud = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hud)

    # Crisp 1px inner bevel around every individual pane
    for idx in range(4):
        px0 = inner_x0 + idx * (pane_w + mullion_w)
        px1 = px0 + pane_w - 1
        hd.rectangle([px0 - 1, inner_y0 - 1, px1 + 1, inner_y1], outline=(*CHERENKOV, 115), width=1)
        hd.rectangle([px0 - 2, inner_y0 - 2, px1 + 2, inner_y1 + 1], outline=(*HULL_SILVER, 48), width=1)

    # 3 vertical 18px machined dark metallic mullions with subtle cyan/silver bevels
    for m in range(3):
        mx0 = inner_x0 + (m + 1) * pane_w + m * mullion_w
        mx1 = mx0 + mullion_w - 1
        # Vertical metallic shading across the 18px mullion
        shades = [
            (9, 12, 18), (13, 18, 26), (17, 23, 34), (21, 28, 41), (24, 32, 46),
            (26, 35, 50), (24, 32, 46), (22, 30, 43), (18, 24, 35),
            (18, 24, 35), (22, 30, 43), (24, 32, 46), (26, 35, 50),
            (24, 32, 46), (21, 28, 41), (17, 23, 34), (13, 18, 26), (9, 12, 18),
        ]
        for dx, col in enumerate(shades):
            hd.line([(mx0 + dx, inner_y0 - 4), (mx0 + dx, inner_y1 + 4)], fill=(*col, 255), width=1)
        # Subtle 1px Cherenkov Cyan inner edge bevels on both sides of the mullion
        hd.line([(mx0, inner_y0), (mx0, inner_y1)], fill=(*CHERENKOV, 130), width=1)
        hd.line([(mx1, inner_y0), (mx1, inner_y1)], fill=(*CHERENKOV, 130), width=1)
        # Center Starlight Silver hairline micro-seam
        mcx = mx0 + mullion_w // 2
        hd.line([(mcx, inner_y0 + 18), (mcx, inner_y1 - 18)], fill=(*HULL_SILVER, 42), width=1)
        # Top & bottom machined fastener ticks
        for ty in (inner_y0 - 13, inner_y1 + 11):
            hd.rectangle([mcx - 2, ty, mcx + 2, ty + 2], fill=(*CHERENKOV, 165))

    # Outer precision corner brackets around bezel housing
    draw_corner_brackets(
        hd,
        (bx0 - 10, by0 - 10, bx1 + 10, by1 + 10),
        arm=28,
        thickness=2,
        color=(*CHERENKOV, 185),
    )

    # Outer subtle telemetry frame marks (well inset from canvas edge for multi-monitor blend)
    hd.line([(bx0, by0 - 38), (bx0 + 110, by0 - 38)], fill=(*HULL_SILVER, 52), width=1)
    hd.line([(bx1 - 110, by0 - 38), (bx1, by0 - 38)], fill=(*HULL_SILVER, 52), width=1)

    # Top bezel understated instrument typography
    f_mono_sm = fonts.get("mono_reg", 18)
    f_mono_b = fonts.get("mono_bold", 20)
    f_title = fonts.get("sans_bold", 26)
    f_credit = fonts.get("sans_reg", 20)

    top_y = by0 - 52
    # Small Cherenkov diamond marker
    hd.polygon([(bx0 + 6, top_y + 11), (bx0 + 12, top_y + 5), (bx0 + 18, top_y + 11), (bx0 + 12, top_y + 17)], fill=(*CHERENKOV, 225))
    draw_tracked_text(
        hd,
        (bx0 + 28, top_y + 1),
        f"OBSERVATORY VIEWPORT  //  {sector_name}",
        f_mono_sm,
        (*HULL_SILVER, 200),
        tracking=3.2,
    )
    draw_tracked_text(
        hd,
        (bx1, top_y + 1),
        f"ARRAY 01–04  •  {coords}",
        f_mono_sm,
        (*TELEMETRY_SLATE, 210),
        tracking=2.4,
        align="right",
    )

    # Bottom bezel instrument typography
    f_built = fonts.get("mono_reg", 15)
    bot_y = by1 + 42
    w1 = draw_tracked_text(hd, (bx0, bot_y), "SPACE EXPLORER", f_title, (*STARLIGHT, 238), tracking=6.0)
    sep_x = bx0 + w1 + 26
    hd.ellipse([sep_x - 3, bot_y + 13, sep_x + 3, bot_y + 19], fill=(*CHERENKOV, 235))
    w2 = draw_tracked_text(
        hd,
        (sep_x + 24, bot_y + 5),
        f"SECTOR {sector_num:02d}",
        f_mono_b,
        (*CHERENKOV, 235),
        tracking=4.5,
    )

    credit_w, _ = measure_tracked(f_credit, CREDIT_TEXT, 1.4)
    draw_tracked_text(
        hd,
        (bx1, bot_y + 4),
        CREDIT_TEXT,
        f_credit,
        (*HULL_SILVER, 198),
        tracking=1.4,
        align="right",
    )
    draw_tracked_text(
        hd,
        (bx1, bot_y + 38),
        BUILT_BY_TEXT,
        f_built,
        (*TELEMETRY_SLATE, 210),
        tracking=2.6,
        align="right",
    )

    # Connecting hairline rule along bottom bezel
    rule_x0 = int(sep_x + 24 + w2 + 34)
    rule_x1 = int(bx1 - credit_w - 36)
    if rule_x1 > rule_x0 + 40:
        ry = bot_y + 16
        hd.line([(rule_x0, ry), (rule_x1, ry)], fill=(*DARK_HULL, 220), width=1)
        hd.line([(rule_x0, ry), (rule_x0 + 48, ry)], fill=(*CHERENKOV, 130), width=1)
        hd.line([(rule_x1 - 48, ry), (rule_x1, ry)], fill=(*HULL_SILVER, 90), width=1)

    # Subtle bottom telemetry calibration ticks under center of viewport
    cx = WIDTH // 2
    tick_y = by1 + 104
    for dx in range(-180, 181, 18):
        th = 7 if dx % 90 == 0 else 3
        col = (*CHERENKOV, 145) if dx == 0 else (*TELEMETRY_SLATE, 95)
        hd.line([(cx + dx, tick_y - th), (cx + dx, tick_y)], fill=col, width=1)

    final = Image.alpha_composite(canvas, hud).convert("RGB")
    final.save(out_path, format="PNG", dpi=DPI, compress_level=6)


def build_panorama(
    source_dir: Path,
    out_path: Path,
    folder: str,
    sector_num: int,
    sector_name: str,
    coords: str,
    fonts: FontBank,
) -> None:
    """Build Seamless Borderless Panorama (2880x1800 @ 400 DPI, zero internal dividers, zero cropping)."""
    canvas = make_cosmic_canvas(seed=200 + sector_num, glow_center=(0.5, 0.48))

    # Stitch 1 + 2 + 3 + 4 edge-to-edge into native 4096x2048 (exact 2:1)
    stitched = Image.new("RGB", (4096, 2048))
    for idx in range(4):
        panel = load_panel(source_dir, folder, idx + 1)
        stitched.paste(panel, (idx * 1024, 0))

    # Scale cleanly with zero cropping to exact 2640x1320 (exact 2:1)
    pan_w, pan_h = 2640, 1320
    pan_x0 = (WIDTH - pan_w) // 2   # 120
    pan_y0 = 226
    pan_x1 = pan_x0 + pan_w
    pan_y1 = pan_y0 + pan_h         # 1546

    resized = stitched.resize((pan_w, pan_h), Image.Resampling.LANCZOS)

    canvas = add_drop_shadow(canvas, (pan_x0, pan_y0, pan_x1, pan_y1), blur=34, alpha=190, offset=(0, 12))
    canvas.paste(resized, (pan_x0, pan_y0))

    hud = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hud)

    # Crisp double hairline frame around the seamless panorama
    hd.rectangle([pan_x0 - 2, pan_y0 - 2, pan_x1 + 1, pan_y1 + 1], outline=(*CHERENKOV, 145), width=2)
    hd.rectangle([pan_x0 - 10, pan_y0 - 10, pan_x1 + 9, pan_y1 + 9], outline=(*HULL_SILVER, 48), width=1)

    # Outer dark-space telemetry border (inset 64px from canvas edges so outer edges remain pure #0b0e14)
    outer_box = (64, 64, WIDTH - 64, HEIGHT - 64)
    hd.rectangle(outer_box, outline=(*DARK_HULL, 150), width=1)
    draw_corner_brackets(hd, outer_box, arm=30, thickness=2, color=(*CHERENKOV, 185))
    draw_corner_brackets(
        hd,
        (pan_x0 - 10, pan_y0 - 10, pan_x1 + 9, pan_y1 + 9),
        arm=20,
        thickness=2,
        color=(*AURORA, 195),
    )

    f_mono_sm = fonts.get("mono_reg", 18)
    f_mono_b = fonts.get("mono_bold", 20)
    f_title = fonts.get("sans_bold", 26)
    f_credit = fonts.get("sans_reg", 20)

    # Quiet top telemetry strip
    top_y = 148
    draw_tracked_text(
        hd,
        (pan_x0, top_y),
        f"PANORAMIC CONTINUUM  //  SECTOR {sector_num:02d}",
        f_mono_sm,
        (*HULL_SILVER, 185),
        tracking=3.4,
    )
    draw_tracked_text(
        hd,
        (pan_x1, top_y),
        coords,
        f_mono_sm,
        (*TELEMETRY_SLATE, 195),
        tracking=2.4,
        align="right",
    )

    # Bottom telemetry bar
    f_built = fonts.get("mono_reg", 15)
    bot_y = pan_y1 + 52
    w1 = draw_tracked_text(hd, (pan_x0, bot_y), "SPACE EXPLORER", f_title, (*STARLIGHT, 240), tracking=6.2)
    sep_x = pan_x0 + w1 + 26
    hd.ellipse([sep_x - 3, bot_y + 13, sep_x + 3, bot_y + 19], fill=(*CHERENKOV, 235))
    w2 = draw_tracked_text(
        hd,
        (sep_x + 24, bot_y + 5),
        f"SECTOR {sector_num:02d}  —  {sector_name}",
        f_mono_b,
        (*CHERENKOV, 225),
        tracking=3.8,
    )

    credit_w, _ = measure_tracked(f_credit, CREDIT_TEXT, 1.4)
    draw_tracked_text(
        hd,
        (pan_x1, bot_y + 4),
        CREDIT_TEXT,
        f_credit,
        (*HULL_SILVER, 198),
        tracking=1.4,
        align="right",
    )
    draw_tracked_text(
        hd,
        (pan_x1, bot_y + 38),
        BUILT_BY_TEXT,
        f_built,
        (*TELEMETRY_SLATE, 210),
        tracking=2.6,
        align="right",
    )

    rule_x0 = int(sep_x + 24 + w2 + 34)
    rule_x1 = int(pan_x1 - credit_w - 36)
    if rule_x1 > rule_x0 + 40:
        ry = bot_y + 16
        hd.line([(rule_x0, ry), (rule_x1, ry)], fill=(*DARK_HULL, 220), width=1)
        hd.line([(rule_x0, ry), (rule_x0 + 48, ry)], fill=(*CHERENKOV, 130), width=1)

    final = Image.alpha_composite(canvas, hud).convert("RGB")
    final.save(out_path, format="PNG", dpi=DPI, compress_level=6)


def build_hero_card(
    source_dir: Path,
    out_path: Path,
    card_num: int,
    folder: str,
    sector_num: int,
    panel_idx: int,
    title: str,
    subtitle: str,
    fonts: FontBank,
) -> None:
    """Build Asymmetric Featured Hero Card (2880x1800 @ 400 DPI, zero cropping).

    Odd card_num  -> Artwork Left  / Typography Right
    Even card_num -> Artwork Right / Typography Left
    """
    artwork_left = (card_num % 2 == 1)
    glow_x = 0.28 if artwork_left else 0.72
    canvas = make_cosmic_canvas(seed=300 + card_num, glow_center=(glow_x, 0.5))

    # Exact uncropped 1:2 vertical hero slice: 740x1480
    art_w, art_h = 740, 1480
    art_y0 = (HEIGHT - art_h) // 2   # 160
    art_y1 = art_y0 + art_h          # 1640
    art_x0 = 230 if artwork_left else (WIDTH - 230 - art_w)  # 230 or 1910
    art_x1 = art_x0 + art_w

    mat_pad = 16
    mat_box = (art_x0 - mat_pad, art_y0 - mat_pad, art_x1 + mat_pad, art_y1 + mat_pad)
    canvas = add_drop_shadow(canvas, mat_box, blur=36, alpha=195, offset=(0, 16))

    # Draw recessed Hull Slate mat
    bg_hud = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bg_hud)
    bd.rectangle(mat_box, fill=(*HULL_SLATE, 255), outline=(*DARK_HULL, 255), width=2)
    canvas = Image.alpha_composite(canvas, bg_hud)

    # Paste uncropped vertical artwork slice
    panel = load_panel(source_dir, folder, panel_idx)
    resized = panel.resize((art_w, art_h), Image.Resampling.LANCZOS)
    canvas.paste(resized, (art_x0, art_y0))

    hud = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hud)

    # Outer quiet cosmic telemetry frame (inset 64px so outer edges stay pure #0b0e14)
    outer_box = (64, 64, WIDTH - 64, HEIGHT - 64)
    hd.rectangle(outer_box, outline=(*DARK_HULL, 145), width=1)
    draw_corner_brackets(hd, outer_box, arm=30, thickness=2, color=(*HULL_SILVER, 145))

    # Crisp Cherenkov Cyan & Hull Silver corner-bracket telemetry frame around artwork
    hd.rectangle([art_x0 - 2, art_y0 - 2, art_x1 + 1, art_y1 + 1], outline=(*CHERENKOV, 175), width=2)
    draw_corner_brackets(
        hd,
        (mat_box[0] - 10, mat_box[1] - 10, mat_box[2] + 10, mat_box[3] + 10),
        arm=34,
        thickness=3,
        color=(*CHERENKOV, 230),
    )
    draw_corner_brackets(
        hd,
        (mat_box[0] - 20, mat_box[1] - 20, mat_box[2] + 20, mat_box[3] + 20),
        arm=18,
        thickness=1,
        color=(*HULL_SILVER, 130),
    )

    # Side telemetry ticks beside artwork frame
    tick_x = (mat_box[2] + 34) if artwork_left else (mat_box[0] - 34)
    for ty in range(art_y0 + 120, art_y1 - 119, 120):
        hd.line([(tick_x - 6, ty), (tick_x + 6, ty)], fill=(*TELEMETRY_SLATE, 130), width=1)
    hd.ellipse([tick_x - 3, HEIGHT // 2 - 3, tick_x + 3, HEIGHT // 2 + 3], fill=(*CHERENKOV, 210))

    # Typography column
    f_eyebrow = fonts.get("mono_bold", 22)
    f_brand = fonts.get("sans_bold", 66)
    f_scene = fonts.get("sans_med", 36)
    f_sub = fonts.get("mono_reg", 20)
    f_credit = fonts.get("sans_reg", 23)
    f_micro = fonts.get("mono_reg", 17)

    # Place typography cleanly balanced opposite the artwork;
    # for even (Artwork-Right / Typography-Left), lift slightly above center
    # so the bottom-left stays open for SpaceExplorerEditorial.qml lockscreen.
    if artwork_left:
        tx = 1230
        base_y = 665
        align = "left"
        emblem_cx = tx + 34
    else:
        tx = 240
        base_y = 540
        align = "left"
        emblem_cx = tx + 34

    # Orbital astrolabe emblem + horizontal accent rule
    draw_astrolabe_emblem(hd, emblem_cx, base_y - 95, radius=28)
    hd.line([(emblem_cx + 48, base_y - 95), (emblem_cx + 260, base_y - 95)], fill=(*CHERENKOV, 135), width=2)
    hd.line([(emblem_cx + 260, base_y - 95), (emblem_cx + 420, base_y - 95)], fill=(*DARK_HULL, 220), width=1)

    # Sector / Panel eyebrow
    draw_tracked_text(
        hd,
        (tx, base_y),
        f"SECTOR {sector_num:02d}  //  PANEL {panel_idx:02d}",
        f_eyebrow,
        (*CHERENKOV, 240),
        tracking=5.5,
        align=align,
    )

    # Main Title: SPACE EXPLORER
    draw_tracked_text(
        hd,
        (tx - 2, base_y + 52),
        "SPACE EXPLORER",
        f_brand,
        (*ZENITH, 248),
        tracking=8.0,
        align=align,
    )

    # Scene title
    draw_tracked_text(
        hd,
        (tx, base_y + 150),
        title,
        f_scene,
        (*BRIGHT_SILVER, 228),
        tracking=6.0,
        align=align,
    )

    # Accent divider bar
    div_y = base_y + 224
    hd.rectangle([tx, div_y, tx + 96, div_y + 3], fill=(*CHERENKOV, 235))
    hd.rectangle([tx + 106, div_y + 1, tx + 480, div_y + 2], fill=(*HULL_SILVER, 85))

    # Technical subtitle
    draw_tracked_text(
        hd,
        (tx, div_y + 34),
        subtitle,
        f_sub,
        (*TELEMETRY_SLATE, 230),
        tracking=3.2,
        align=align,
    )

    # Artist attribution & builder signature
    draw_tracked_text(
        hd,
        (tx, div_y + 92),
        CREDIT_TEXT,
        f_credit,
        (*HULL_SILVER, 212),
        tracking=1.8,
        align=align,
    )
    draw_tracked_text(
        hd,
        (tx, div_y + 132),
        BUILT_BY_TEXT,
        f_micro,
        (*TELEMETRY_SLATE, 215),
        tracking=2.8,
        align=align,
    )

    # Subtle corner archival plate tag opposite the artwork top
    tag_x = (WIDTH - 120) if artwork_left else 120
    tag_align = "right" if artwork_left else "left"
    draw_tracked_text(
        hd,
        (tag_x, 112),
        f"PLATE {card_num:02d} / 14  •  LATENT CONTINUUM",
        f_micro,
        (*TELEMETRY_SLATE, 175),
        tracking=2.8,
        align=tag_align,
    )
    draw_tracked_text(
        hd,
        (tag_x, HEIGHT - 134),
        "OMARCHY 4.6  •  DEEP COSMIC VOID",
        f_micro,
        (*TELEMETRY_SLATE, 155),
        tracking=2.8,
        align=tag_align,
    )

    final = Image.alpha_composite(canvas, hud).convert("RGB")
    final.save(out_path, format="PNG", dpi=DPI, compress_level=6)


def _render_job(job: tuple) -> str:
    kind = job[0]
    fonts = FontBank()
    if kind == "viewport":
        _, source_dir, out_path, folder, sector_num, sector_name, coords = job
        build_viewport(source_dir, out_path, folder, sector_num, sector_name, coords, fonts)
        return f"  [viewport {sector_num:02d}/07] {out_path.name}"
    if kind == "panorama":
        _, source_dir, out_path, folder, sector_num, sector_name, coords = job
        build_panorama(source_dir, out_path, folder, sector_num, sector_name, coords, fonts)
        return f"  [panorama {sector_num:02d}/07] {out_path.name}"
    if kind == "hero":
        _, source_dir, out_path, idx, folder, sector_num, panel_idx, title, subtitle = job
        build_hero_card(source_dir, out_path, idx, folder, sector_num, panel_idx, title, subtitle, fonts)
        return f"  [hero     {idx:02d}/14] {out_path.name}"
    raise ValueError(f"Unknown job kind: {kind}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate 28 Space Explorer 2880x1800 @ 400 DPI wallpapers.")
    parser.add_argument("--source-dir", required=True, type=Path, help="Directory containing Set1..Set7 folders.")
    parser.add_argument("--output-dir", default=Path("backgrounds"), type=Path, help="Output directory for PNG wallpapers.")
    parser.add_argument("--workers", type=int, default=min(8, os.cpu_count() or 4), help="Parallel worker processes.")
    args = parser.parse_args()

    source_dir: Path = args.source_dir.expanduser().resolve()
    out_dir: Path = args.output_dir.expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    fonts = FontBank()
    print(f"Resolved fonts: sans={Path(fonts.sans_bold).name}, mono={Path(fonts.mono_bold).name}")

    jobs: list[tuple] = []
    for folder, sector_num, sector_name, coords in SECTORS:
        out_path = out_dir / f"space_explorer_viewport_{sector_num:02d}.png"
        jobs.append(("viewport", source_dir, out_path, folder, sector_num, sector_name, coords))
    for folder, sector_num, sector_name, coords in SECTORS:
        out_path = out_dir / f"space_explorer_panorama_{sector_num:02d}.png"
        jobs.append(("panorama", source_dir, out_path, folder, sector_num, sector_name, coords))
    for idx, (folder, sector_num, panel_idx, title, subtitle) in enumerate(HERO_PANELS, start=1):
        out_path = out_dir / f"space_explorer_panel_{idx:02d}.png"
        jobs.append(("hero", source_dir, out_path, idx, folder, sector_num, panel_idx, title, subtitle))

    with concurrent.futures.ProcessPoolExecutor(max_workers=max(1, args.workers)) as pool:
        for msg in pool.map(_render_job, jobs):
            print(msg, flush=True)

    print("Done: generated 28 wallpapers at 2880x1800 (400 DPI).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
