"""Generate all 25 monochrome 16-bit pixel-art SVG assets for NOXSANS.EXE.

Run from repository root:
    python generator/generate_pixel_art.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from generator.palette import (
    ASH_MID,
    CHARCOAL,
    FROST,
    GRAPHITE,
    INK_DEEP,
    MID_GRAY,
    OBSIDIAN,
    PEWTER,
    SILVER,
    SLATE_DARK,
    STEEL_DARK,
    WHITE,
)
from generator.pixel_engine import PixelCanvas
from generator.sprite_generator import (
    generate_avatar_svg,
    generate_expressions_sheet_svg,
    generate_idle_svg,
    generate_poses_sheet_svg,
)

ASSETS = ROOT / "assets"


# =========================================================================
# 1. SKILL INVENTORY ICONS (32x32 grid, scaled 2x -> 64x64)
# =========================================================================

def _new_skill_slot() -> PixelCanvas:
    c = PixelCanvas(32, 32, bg=OBSIDIAN)
    c.draw_hud_frame(0, 0, 32, 32, bg=CHARCOAL, border=MID_GRAY, corner=SILVER, inner=GRAPHITE)
    c.dither_rect(3, 3, 26, 26, CHARCOAL, SLATE_DARK, step=2)
    return c


def make_programming_weapons() -> PixelCanvas:
    c = _new_skill_slot()
    # Diagonal pixel greatsword
    c.line(8, 23, 22, 9, SILVER)
    c.line(9, 23, 23, 9, WHITE)
    c.line(8, 22, 22, 8, PEWTER)
    # Tip highlight
    c.rect(22, 7, 2, 2, WHITE)
    # Blade dark fuller
    c.line(12, 19, 20, 11, ASH_MID)
    # Crossguard
    c.line(7, 17, 14, 24, MID_GRAY)
    c.line(8, 17, 14, 23, SILVER)
    c.px(7, 17, WHITE)
    c.px(14, 24, WHITE)
    # Hilt & pommel
    c.line(6, 25, 9, 22, GRAPHITE)
    c.line(6, 24, 8, 22, ASH_MID)
    c.rect(5, 25, 2, 2, WHITE)
    # Subtle code angle brackets </>
    c.px(7, 9, SILVER); c.px(6, 10, SILVER); c.px(7, 11, SILVER)
    c.px(24, 20, SILVER); c.px(25, 21, SILVER); c.px(24, 22, SILVER)
    c.line(21, 23, 23, 19, PEWTER)
    return c


def make_web_equipment() -> PixelCanvas:
    c = _new_skill_slot()
    # Browser window
    c.rect(4, 7, 24, 18, INK_DEEP)
    c.outline_rect(4, 7, 24, 18, SILVER)
    c.rect(4, 7, 24, 4, GRAPHITE)
    c.rect(4, 11, 24, 1, MID_GRAY)
    # Traffic control dots (monochrome squares)
    c.px(6, 9, WHITE)
    c.px(8, 9, SILVER)
    c.px(10, 9, MID_GRAY)
    # Layout wire blocks
    c.rect(7, 14, 8, 8, STEEL_DARK)
    c.rect(7, 14, 8, 2, PEWTER)
    c.rect(17, 14, 8, 2, SILVER)
    c.rect(17, 17, 8, 1, MID_GRAY)
    c.rect(17, 19, 6, 1, MID_GRAY)
    c.rect(17, 21, 4, 1, ASH_MID)
    # Globe / bracket accent inside left panel
    c.outline_rect(9, 17, 4, 4, WHITE)
    c.rect(10, 18, 2, 2, CHARCOAL)
    return c


def make_database_storage() -> PixelCanvas:
    c = _new_skill_slot()
    # Three-tier stacked cylindrical data store
    for tier, top_y in enumerate((6, 13, 20)):
        c.rect(7, top_y + 1, 18, 5, STEEL_DARK if tier == 1 else GRAPHITE)
        c.rect(7, top_y + 1, 3, 5, PEWTER)
        c.rect(22, top_y + 1, 3, 5, INK_DEEP)
        # Top cap rim
        c.rect(9, top_y, 14, 1, WHITE if tier == 0 else SILVER)
        c.px(8, top_y + 1, SILVER)
        c.px(23, top_y + 1, SILVER)
        # Bottom arc
        c.rect(8, top_y + 5, 16, 1, MID_GRAY)
        c.rect(9, top_y + 6, 14, 1, SILVER if tier == 2 else ASH_MID)
        # Status indicator LEDs (monochrome)
        c.rect(18, top_y + 3, 2, 1, WHITE)
        c.px(21, top_y + 3, PEWTER)
    # Top oval highlight fill
    c.rect(9, 7, 14, 2, SILVER)
    c.rect(11, 7, 10, 1, FROST)
    return c


def make_data_science_lab() -> PixelCanvas:
    c = _new_skill_slot()
    # Erlenmeyer flask
    c.rect(13, 5, 6, 2, WHITE)
    c.rect(14, 7, 4, 6, SILVER)
    c.rect(15, 7, 2, 6, CHARCOAL)
    # Flask flared body
    for i in range(11):
        y = 13 + i
        half = 2 + int(i * 0.75)
        cx = 16
        c.px(cx - half, y, WHITE)
        c.px(cx + half, y, SILVER)
        c.rect(cx - half + 1, y, half * 2 - 1, 1, CHARCOAL)
        # Liquid fill in lower half
        if i >= 5:
            c.dither_rect(cx - half + 1, y, half * 2 - 1, 1, SILVER, PEWTER, step=2)
    c.rect(7, 24, 18, 2, WHITE)
    c.rect(8, 23, 16, 1, MID_GRAY)
    # Rising data bubbles
    c.rect(14, 14, 2, 2, FROST)
    c.px(18, 12, WHITE)
    c.px(15, 9, SILVER)
    # Tiny side bar chart ticks
    c.rect(24, 16, 2, 4, PEWTER)
    c.rect(27, 12, 2, 8, WHITE)
    c.rect(24, 21, 5, 1, MID_GRAY)
    return c


def make_design_tools() -> PixelCanvas:
    c = _new_skill_slot()
    # Pixel alignment frame corners
    c.rect(5, 5, 4, 1, MID_GRAY); c.rect(5, 5, 1, 4, MID_GRAY)
    c.rect(23, 5, 4, 1, MID_GRAY); c.rect(26, 5, 1, 4, MID_GRAY)
    c.rect(5, 26, 4, 1, MID_GRAY); c.rect(5, 23, 1, 4, MID_GRAY)
    c.rect(23, 26, 4, 1, MID_GRAY); c.rect(26, 23, 1, 4, MID_GRAY)
    # Fountain / vector pen nib pointing down-right
    c.line(8, 9, 20, 21, WHITE)
    c.line(9, 8, 21, 20, SILVER)
    # Pen body diamond
    for i in range(6):
        c.rect(10 + i, 10 + i, 4, 1, SILVER if i % 2 == 0 else FROST)
    c.rect(18, 18, 4, 4, WHITE)
    c.rect(21, 21, 3, 3, SILVER)
    c.px(23, 23, WHITE)
    # Anchor hole inside nib
    c.px(17, 17, OBSIDIAN)
    # Vector handle squares
    c.rect(7, 19, 3, 3, WHITE)
    c.px(8, 20, OBSIDIAN)
    c.rect(19, 7, 3, 3, WHITE)
    c.px(20, 8, OBSIDIAN)
    c.line(10, 19, 19, 10, PEWTER)
    return c


def make_deployment_equipment() -> PixelCanvas:
    c = _new_skill_slot()
    # Server rack tower
    c.rect(6, 7, 15, 19, INK_DEEP)
    c.outline_rect(6, 7, 15, 19, SILVER)
    for row_y in (10, 15, 20):
        c.rect(8, row_y, 11, 3, GRAPHITE)
        c.rect(9, row_y + 1, 5, 1, MID_GRAY)
        c.px(16, row_y + 1, WHITE)
        c.px(18, row_y + 1, PEWTER)
    # Uplink arrow + signal waves
    c.rect(24, 11, 2, 9, WHITE)
    c.px(23, 12, WHITE); c.px(26, 12, WHITE)
    c.px(22, 13, SILVER); c.px(27, 13, SILVER)
    # Signal arc pixels above rack
    c.rect(11, 4, 5, 1, PEWTER)
    c.rect(12, 5, 3, 1, SILVER)
    c.rect(23, 7, 4, 1, WHITE)
    c.px(22, 8, SILVER); c.px(27, 8, SILVER)
    return c


def make_hardware_networking() -> PixelCanvas:
    c = _new_skill_slot()
    # IC microchip pins
    for offset in (10, 14, 18, 22):
        c.rect(offset, 5, 1, 3, SILVER)
        c.rect(offset, 24, 1, 3, SILVER)
        c.rect(5, offset, 3, 1, SILVER)
        c.rect(24, offset, 3, 1, SILVER)
    # Chip package
    c.rect(8, 8, 16, 16, INK_DEEP)
    c.outline_rect(8, 8, 16, 16, WHITE)
    c.outline_rect(10, 10, 12, 12, ASH_MID)
    # Inner core die + node trace
    c.rect(13, 13, 6, 6, GRAPHITE)
    c.outline_rect(13, 13, 6, 6, SILVER)
    c.rect(15, 15, 2, 2, WHITE)
    # Corner orientation notch
    c.px(10, 10, WHITE)
    return c


def make_gaming_platforms() -> PixelCanvas:
    c = _new_skill_slot()
    # Retro controller shell
    c.rect(6, 10, 20, 11, GRAPHITE)
    c.rect(4, 12, 24, 10, STEEL_DARK)
    c.rect(4, 19, 6, 5, GRAPHITE)
    c.rect(22, 19, 6, 5, GRAPHITE)
    c.rect(6, 9, 20, 1, WHITE)
    c.rect(4, 11, 2, 1, WHITE)
    c.rect(26, 11, 2, 1, WHITE)
    c.rect(10, 21, 12, 1, MID_GRAY)
    c.rect(4, 24, 6, 1, SILVER)
    c.rect(22, 24, 6, 1, SILVER)
    # Left edge & right edge highlights
    c.rect(3, 12, 1, 12, SILVER)
    c.rect(28, 12, 1, 12, SILVER)
    # D-Pad (cross)
    c.rect(9, 13, 2, 6, WHITE)
    c.rect(7, 15, 6, 2, WHITE)
    c.rect(9, 15, 2, 2, ASH_MID)
    # Start / Select bars
    c.rect(14, 17, 2, 1, SILVER)
    c.rect(17, 17, 2, 1, SILVER)
    # Action buttons A/B
    c.rect(21, 13, 2, 2, WHITE)
    c.rect(23, 15, 2, 2, FROST)
    c.rect(19, 15, 2, 2, SILVER)
    c.rect(21, 17, 2, 2, PEWTER)
    return c


# =========================================================================
# 2. PROJECT QUEST THUMBNAILS (128x72 grid, scaled 3x -> 384x216)
# =========================================================================

def _new_quest_card(tag_text: str) -> PixelCanvas:
    c = PixelCanvas(128, 72, bg=OBSIDIAN)
    c.draw_hud_frame(0, 0, 128, 72, bg=CHARCOAL, border=MID_GRAY, corner=WHITE, inner=GRAPHITE)
    # Top HUD bar
    c.rect(3, 3, 122, 10, INK_DEEP)
    c.rect(3, 13, 122, 1, ASH_MID)
    c.draw_text(tag_text, 6, 5, WHITE, scale=1, letter_spacing=1, compact=True)
    # Right-aligned status pips
    c.rect(108, 6, 3, 3, SILVER)
    c.rect(113, 6, 3, 3, MID_GRAY)
    c.rect(118, 6, 3, 3, GRAPHITE)
    # Subtle dithered floor horizon
    c.dither_rect(3, 56, 122, 13, OBSIDIAN, SLATE_DARK, step=2)
    c.rect(3, 56, 122, 1, MID_GRAY)
    return c


def make_quest_library() -> PixelCanvas:
    c = _new_quest_card("QUEST 01 // ARCHIVE")
    # Background bookshelves
    for shelf_x in (10, 38):
        c.rect(shelf_x, 18, 22, 38, INK_DEEP)
        c.outline_rect(shelf_x, 18, 22, 38, ASH_MID)
        for ry in (21, 30, 39, 48):
            c.rect(shelf_x + 1, ry + 6, 20, 1, MID_GRAY)
            # Books with varying heights and grayscale values
            bx = shelf_x + 2
            colors = [SILVER, PEWTER, WHITE, ASH_MID, STEEL_DARK, SILVER]
            for idx, bw in enumerate((2, 3, 2, 3, 2, 3)):
                bh = 5 + (idx % 2)
                c.rect(bx, ry + (6 - bh), bw, bh, colors[(idx + shelf_x) % len(colors)])
                bx += bw + 1
    # Reading desk + catalog terminal on the right
    c.rect(68, 44, 48, 3, SILVER)
    c.rect(72, 47, 4, 9, GRAPHITE)
    c.rect(108, 47, 4, 9, GRAPHITE)
    # Monitor
    c.rect(74, 24, 28, 17, INK_DEEP)
    c.outline_rect(74, 24, 28, 17, WHITE)
    c.rect(76, 26, 24, 13, CHARCOAL)
    c.rect(78, 28, 14, 1, WHITE)
    c.rect(78, 31, 20, 1, SILVER)
    c.rect(78, 33, 16, 1, PEWTER)
    c.rect(78, 35, 11, 1, MID_GRAY)
    c.rect(86, 41, 4, 3, MID_GRAY)
    c.rect(82, 43, 12, 1, SILVER)
    # Stack of books on desk edge
    c.rect(104, 39, 10, 5, PEWTER)
    c.rect(105, 40, 8, 1, WHITE)
    c.rect(105, 42, 8, 1, CHARCOAL)
    # Open book emblem floating above shelf
    c.rect(24, 22, 12, 7, OBSIDIAN)
    c.rect(25, 23, 4, 5, WHITE)
    c.rect(31, 23, 4, 5, FROST)
    c.rect(30, 23, 1, 5, MID_GRAY)
    return c


def make_quest_pos() -> PixelCanvas:
    c = _new_quest_card("QUEST 02 // POS TERMINAL")
    # Counter desk
    c.rect(8, 48, 112, 4, SILVER)
    c.dither_rect(8, 52, 112, 4, GRAPHITE, STEEL_DARK, step=2)
    # Retro cash register / POS terminal
    c.rect(22, 24, 36, 24, INK_DEEP)
    c.outline_rect(22, 24, 36, 24, WHITE)
    # Screen
    c.rect(25, 27, 30, 11, CHARCOAL)
    c.outline_rect(25, 27, 30, 11, SILVER)
    c.draw_text("TOTAL", 28, 30, WHITE, scale=1, letter_spacing=1, compact=True)
    c.rect(28, 36, 14, 1, SILVER)
    c.rect(47, 36, 5, 1, WHITE)
    # Keypad
    for ky in range(2):
        for kx in range(5):
            c.rect(26 + kx * 6, 40 + ky * 3, 4, 2, PEWTER if (kx + ky) % 2 == 0 else SILVER)
    # Receipt paper scroll coming out of top
    c.rect(44, 16, 12, 9, WHITE)
    c.rect(44, 16, 12, 1, FROST)
    c.rect(46, 18, 8, 1, GRAPHITE)
    c.rect(46, 20, 6, 1, MID_GRAY)
    c.rect(46, 22, 8, 1, GRAPHITE)
    # Steaming pixel meal bowl beside terminal
    c.oval(88, 44, 14, 5, SILVER)
    c.rect(74, 41, 28, 3, CHARCOAL)
    c.rect(75, 42, 26, 2, WHITE)
    c.oval(88, 41, 13, 2, FROST)
    c.rect(79, 46, 18, 2, MID_GRAY)
    # Chopsticks & steam wisps
    c.line(83, 41, 98, 26, SILVER)
    c.line(87, 41, 102, 27, PEWTER)
    c.line(78, 35, 78, 29, PEWTER)
    c.px(79, 32, SILVER)
    c.line(84, 34, 84, 27, WHITE)
    c.px(83, 30, SILVER)
    c.line(90, 35, 90, 29, PEWTER)
    return c


def make_quest_healthymeal() -> PixelCanvas:
    c = _new_quest_card("QUEST 03 // HEALTHYMEAL")
    # Meal box / bento frame on left-center
    c.rect(16, 20, 52, 33, INK_DEEP)
    c.outline_rect(16, 20, 52, 33, WHITE)
    c.rect(42, 20, 1, 33, SILVER)
    c.rect(42, 36, 26, 1, SILVER)
    # Left compartment: large pixel bowl + leaf emblem
    c.oval(29, 36, 10, 10, CHARCOAL)
    c.oval(29, 36, 9, 9, SILVER)
    c.oval(29, 36, 7, 7, GRAPHITE)
    # Pixel leaf
    c.oval(29, 36, 4, 3, WHITE)
    c.line(25, 39, 33, 33, OBSIDIAN)
    c.px(30, 34, WHITE)
    # Top-right compartment: grain bars
    for i in range(4):
        c.rect(46 + i * 5, 25, 3, 7, FROST if i % 2 == 0 else PEWTER)
    # Bottom-right compartment: fruit/seed dots
    c.oval(49, 44, 3, 3, WHITE)
    c.oval(58, 44, 3, 3, SILVER)
    c.px(48, 43, GRAPHITE)
    c.px(57, 43, GRAPHITE)
    # Right side: segmented RPG nutrition bars (thematic visual, zero numeric claims)
    labels = ("VIT", "PRO", "BAL")
    fills = (7, 6, 8)
    for idx, (lbl, fill) in enumerate(zip(labels, fills)):
        ry = 22 + idx * 11
        c.draw_text(lbl, 76, ry, WHITE, scale=1, letter_spacing=1, compact=True)
        for seg in range(8):
            sx = 76 + seg * 5
            col = WHITE if seg < fill else GRAPHITE
            c.rect(sx, ry + 6, 4, 3, col)
    return c


def make_quest_datascience() -> PixelCanvas:
    c = _new_quest_card("QUEST 04 // DATA SCIENCE")
    # Wide retro CRT analytics monitor
    c.rect(14, 18, 100, 35, INK_DEEP)
    c.outline_rect(14, 18, 100, 35, WHITE)
    c.rect(16, 20, 96, 31, CHARCOAL)
    # Subtle axis grid ticks
    for gy in (26, 32, 38, 44):
        c.rect(22, gy, 48, 1, GRAPHITE)
    # Bar chart panel (left)
    heights = (8, 14, 10, 20, 16, 23)
    for idx, h in enumerate(heights):
        bx = 24 + idx * 7
        c.rect(bx, 47 - h, 5, h, WHITE if idx in (3, 5) else SILVER)
        c.rect(bx, 47 - h, 1, h, FROST)
        c.rect(bx + 4, 47 - h, 1, h, PEWTER)
    # Divider
    c.rect(72, 22, 1, 27, MID_GRAY)
    # Trend line + scatter dots (right)
    pts = [(77, 43), (84, 36), (91, 39), (98, 29), (106, 25)]
    for i in range(len(pts) - 1):
        c.line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], SILVER)
    for px, py in pts:
        c.rect(px - 1, py - 1, 3, 3, WHITE)
    # Scatter markers
    for sx, sy in ((79, 31), (88, 27), (95, 42), (103, 34)):
        c.px(sx, sy, PEWTER)
    # Base axis line
    c.rect(22, 47, 86, 1, SILVER)
    # Monitor stand
    c.rect(58, 53, 12, 3, MID_GRAY)
    return c


# =========================================================================
# 3. THEMATIC RPG MEDALLIONS (48x48 grid, scaled 2x -> 96x96)
# =========================================================================

def _new_medallion() -> PixelCanvas:
    c = PixelCanvas(48, 48, bg=OBSIDIAN)
    # Octagonal stepped RPG medallion silhouette
    c.oval(24, 24, 20, 20, MID_GRAY)
    c.oval(24, 24, 18, 18, WHITE)
    c.oval(24, 24, 16, 16, OBSIDIAN)
    c.oval(24, 24, 14, 14, CHARCOAL)
    c.dither_rect(12, 12, 24, 24, CHARCOAL, SLATE_DARK, step=2)
    # Re-clip outer obsidian rim
    for y in range(48):
        for x in range(48):
            nx = (x - 24) / 14.2
            ny = (y - 24) / 14.2
            if nx * nx + ny * ny > 1.0:
                if ((x - 24) / 16.2) ** 2 + ((y - 24) / 16.2) ** 2 <= 1.0:
                    c.px(x, y, OBSIDIAN)
                elif ((x - 24) / 18.2) ** 2 + ((y - 24) / 18.2) ** 2 <= 1.0:
                    c.px(x, y, WHITE)
                elif ((x - 24) / 20.2) ** 2 + ((y - 24) / 20.2) ** 2 <= 1.0:
                    c.px(x, y, MID_GRAY)
                else:
                    c.px(x, y, OBSIDIAN)
    # Cardinal rivets
    for rx, ry in ((24, 6), (24, 42), (6, 24), (42, 24)):
        c.rect(rx - 1, ry - 1, 2, 2, OBSIDIAN)
        c.px(rx, ry, WHITE)
    return c


def make_medallion_builder() -> PixelCanvas:
    c = _new_medallion()
    # Anvil base
    c.rect(14, 29, 20, 4, SILVER)
    c.rect(17, 26, 14, 3, PEWTER)
    c.rect(12, 22, 24, 4, WHITE)
    c.rect(10, 22, 3, 2, SILVER)
    c.rect(35, 22, 3, 2, SILVER)
    # Hammer hovering above
    c.line(23, 19, 31, 11, SILVER)
    c.rect(18, 12, 7, 5, WHITE)
    c.rect(19, 13, 5, 3, PEWTER)
    return c


def make_medallion_explorer() -> PixelCanvas:
    c = _new_medallion()
    # Compass rose
    c.oval(24, 24, 10, 10, SILVER)
    c.oval(24, 24, 8, 8, CHARCOAL)
    # North/South/East/West star spikes
    c.line(24, 13, 24, 35, WHITE)
    c.line(13, 24, 35, 24, WHITE)
    c.line(17, 17, 31, 31, PEWTER)
    c.line(31, 17, 17, 31, PEWTER)
    # Needle diamond pointing north-east
    c.rect(22, 22, 5, 5, WHITE)
    c.px(24, 24, OBSIDIAN)
    c.rect(27, 17, 3, 3, WHITE)
    c.line(25, 23, 29, 19, FROST)
    return c


def make_medallion_solver() -> PixelCanvas:
    c = _new_medallion()
    # Pixel key silhouette
    c.oval(18, 21, 5, 5, WHITE)
    c.oval(18, 21, 2, 2, CHARCOAL)
    c.rect(22, 20, 13, 3, WHITE)
    c.rect(29, 23, 2, 4, SILVER)
    c.rect(33, 23, 2, 5, SILVER)
    # Small interlocking gear bottom-left
    c.oval(17, 31, 3, 3, PEWTER)
    c.px(17, 31, OBSIDIAN)
    for gx, gy in ((17, 27), (17, 35), (13, 31), (21, 31)):
        c.px(gx, gy, SILVER)
    return c


def make_medallion_learner() -> PixelCanvas:
    c = _new_medallion()
    # Open pixel book
    c.rect(13, 22, 10, 12, WHITE)
    c.rect(25, 22, 10, 12, FROST)
    c.rect(23, 22, 2, 12, MID_GRAY)
    c.rect(15, 25, 6, 1, GRAPHITE)
    c.rect(15, 28, 6, 1, GRAPHITE)
    c.rect(27, 25, 6, 1, GRAPHITE)
    c.rect(27, 28, 6, 1, GRAPHITE)
    # Level-up pixel chevron above book
    c.line(19, 19, 24, 14, WHITE)
    c.line(29, 19, 24, 14, WHITE)
    c.line(19, 18, 24, 13, SILVER)
    c.line(29, 18, 24, 13, SILVER)
    return c


# =========================================================================
# 4. INTERFACE / HUD ELEMENTS (assets/interface/)
# =========================================================================

def make_hero_title() -> PixelCanvas:
    # 240x44 pixel grid scaled 3x -> 720x132
    w, h = 240, 44
    c = PixelCanvas(w, h, bg=OBSIDIAN)
    c.draw_hud_frame(0, 0, w, h, bg=CHARCOAL, border=MID_GRAY, corner=WHITE, inner=GRAPHITE)
    # Subtle side dither rails (narrow enough to give title generous padding)
    c.dither_rect(4, 4, 10, h - 8, CHARCOAL, SLATE_DARK, step=2)
    c.dither_rect(w - 14, 4, 10, h - 8, CHARCOAL, SLATE_DARK, step=2)
    c.rect(15, 5, 1, h - 10, GRAPHITE)
    c.rect(w - 16, 5, 1, h - 10, GRAPHITE)
    # Corner pixel reticle accents
    for sy in (9, 13, 17, 25, 29, 33):
        c.rect(6, sy, 6, 1, ASH_MID if sy != 17 else WHITE)
        c.rect(w - 12, sy, 6, 1, ASH_MID if sy != 17 else WHITE)
    # Main crisp 3x bitmap title: NOXSANS.EXE
    c.draw_text_centered(
        "NOXSANS.EXE",
        y=8,
        color=WHITE,
        scale=3,
        letter_spacing=1,
        shadow_color=OBSIDIAN,
    )
    # Subtle divider line beneath title
    c.rect(36, 31, w - 72, 1, MID_GRAY)
    c.rect(118, 30, 4, 3, WHITE)
    c.px(119, 31, OBSIDIAN)
    c.px(120, 31, OBSIDIAN)
    # Subtitle in crisp compact pixel font
    c.draw_text_centered(
        "RETRO RPG DEVELOPER PROFILE",
        y=35,
        color=SILVER,
        scale=1,
        letter_spacing=1,
        compact=True,
    )
    return c


def make_divider() -> PixelCanvas:
    # 240x8 scaled 3x -> 720x24
    w, h = 240, 8
    c = PixelCanvas(w, h, bg=OBSIDIAN)
    c.rect(4, 3, 108, 1, GRAPHITE)
    c.rect(4, 4, 108, 1, MID_GRAY)
    c.rect(128, 3, 108, 1, GRAPHITE)
    c.rect(128, 4, 108, 1, MID_GRAY)
    # Stepped pixel ends
    c.rect(2, 2, 2, 4, SILVER)
    c.rect(236, 2, 2, 4, SILVER)
    # Centered pixel diamond emblem
    c.rect(116, 3, 8, 2, MID_GRAY)
    c.rect(118, 1, 4, 6, SILVER)
    c.rect(119, 2, 2, 4, WHITE)
    c.px(120, 3, OBSIDIAN)
    return c


def make_status_hud() -> PixelCanvas:
    # 240x56 scaled 3x -> 720x168 (thematic RPG focus bars, no fake numeric percentages)
    w, h = 240, 56
    c = PixelCanvas(w, h, bg=OBSIDIAN)
    c.draw_hud_frame(0, 0, w, h, bg=CHARCOAL, border=MID_GRAY, corner=WHITE, inner=GRAPHITE)
    # Header bar
    c.rect(4, 4, w - 8, 9, INK_DEEP)
    c.rect(4, 13, w - 8, 1, ASH_MID)
    c.draw_text("CLASS: SOFTWARE DEVELOPER", 8, 6, WHITE, scale=1, letter_spacing=1, compact=True)
    c.draw_text("MODE: MONOCHROME", 164, 6, SILVER, scale=1, letter_spacing=1, compact=True)

    # Left mini RPG emblem (shield)
    c.rect(10, 21, 18, 22, GRAPHITE)
    c.outline_rect(10, 21, 18, 22, WHITE)
    c.rect(12, 23, 14, 18, OBSIDIAN)
    c.draw_text("NX", 15, 29, WHITE, scale=1, letter_spacing=1, compact=True)
    c.rect(13, 37, 12, 1, SILVER)

    # Four thematic segmented RPG focus bars (2 columns x 2 rows)
    bars = [
        (38, 21, "WEB DEV", 8),
        (138, 21, "BACKEND", 8),
        (38, 37, "DATABASE", 7),
        (138, 37, "SECURITY", 6),
    ]
    for bx, by, label, filled in bars:
        c.draw_text(label, bx, by, WHITE, scale=1, letter_spacing=1, compact=True)
        for seg in range(10):
            sx = bx + seg * 9
            col = WHITE if seg < filled else GRAPHITE
            c.rect(sx, by + 7, 7, 4, col)
            if seg < filled:
                c.rect(sx, by + 7, 7, 1, FROST)
    return c


def make_arcade_header() -> PixelCanvas:
    # 240x24 scaled 3x -> 720x72
    w, h = 240, 24
    c = PixelCanvas(w, h, bg=OBSIDIAN)
    c.draw_hud_frame(0, 0, w, h, bg=CHARCOAL, border=MID_GRAY, corner=WHITE, inner=GRAPHITE)
    # Left pixel Pac-style icon
    c.oval(14, 12, 5, 5, WHITE)
    c.rect(15, 11, 5, 2, CHARCOAL)
    c.px(15, 9, OBSIDIAN)
    # Trail pellets
    c.rect(23, 11, 2, 2, SILVER)
    c.rect(29, 11, 2, 2, MID_GRAY)
    # Title
    c.draw_text_centered(
        "PIXEL ARCADE // CONTRIBUTION LOG",
        y=9,
        color=WHITE,
        scale=1,
        letter_spacing=1,
        compact=True,
    )
    # Right pixel snake segment trail
    c.rect(208, 11, 4, 2, MID_GRAY)
    c.rect(213, 11, 4, 2, SILVER)
    c.rect(218, 11, 4, 2, FROST)
    c.rect(223, 10, 4, 4, WHITE)
    c.px(225, 11, OBSIDIAN)
    return c


def make_footer_transmission() -> PixelCanvas:
    # 240x40 scaled 3x -> 720x120
    w, h = 240, 40
    c = PixelCanvas(w, h, bg=OBSIDIAN)
    c.draw_hud_frame(0, 0, w, h, bg=CHARCOAL, border=MID_GRAY, corner=WHITE, inner=GRAPHITE)
    # Left & right signal bars aligned beside top title (clear of tagline below)
    for idx, bh in enumerate((3, 5, 7, 9)):
        c.rect(12 + idx * 4, 16 - bh, 2, bh, SILVER if idx < 3 else WHITE)
        c.rect(w - 14 - idx * 4, 16 - bh, 2, bh, SILVER if idx < 3 else WHITE)
    c.draw_text_centered("NOXSANS.EXE", y=9, color=WHITE, scale=1, letter_spacing=2, compact=False)
    c.rect(56, 19, w - 112, 1, MID_GRAY)
    c.draw_text_centered(
        "END OF TRANSMISSION",
        y=23,
        color=WHITE,
        scale=1,
        letter_spacing=1,
        compact=True,
    )
    c.draw_text_centered(
        "ENGINEERING INTELLIGENCE, BUILDING POSSIBILITIES.",
        y=31,
        color=SILVER,
        scale=1,
        letter_spacing=1,
        compact=True,
    )
    return c


def main() -> None:
    generated: list[Path] = []

    # 1. Character sprites (4)
    generated.append(generate_avatar_svg(ASSETS / "character" / "noxsans-avatar.svg", scale=4))
    generated.append(generate_idle_svg(ASSETS / "character" / "noxsans-idle.svg", scale=4))
    generated.append(generate_poses_sheet_svg(ASSETS / "character" / "noxsans-poses.svg", scale=3))
    generated.append(generate_expressions_sheet_svg(ASSETS / "character" / "noxsans-expressions.svg", scale=3))

    # 2. Skill inventory icons (8)
    skill_specs = [
        ("programming-weapons.svg", make_programming_weapons(), "Programming Weapons Pixel Icon"),
        ("web-equipment.svg", make_web_equipment(), "Web Development Equipment Pixel Icon"),
        ("database-storage.svg", make_database_storage(), "Database Storage Pixel Icon"),
        ("data-science-lab.svg", make_data_science_lab(), "Data Science Laboratory Pixel Icon"),
        ("design-tools.svg", make_design_tools(), "Design Tools Pixel Icon"),
        ("deployment-equipment.svg", make_deployment_equipment(), "Deployment Equipment Pixel Icon"),
        ("hardware-networking.svg", make_hardware_networking(), "Hardware and Networking Pixel Icon"),
        ("gaming-platforms.svg", make_gaming_platforms(), "Gaming Platforms Pixel Icon"),
    ]
    for filename, canvas, title in skill_specs:
        generated.append(canvas.save_svg(ASSETS / "skills" / filename, scale=2, title=title))

    # 3. Project quest thumbnails (4)
    quest_specs = [
        ("library-management.svg", make_quest_library(), "Library Management System Pixel Quest Card"),
        ("pos-rumah-makan.svg", make_quest_pos(), "POS Rumah Makan Pixel Quest Card"),
        ("healthymeal.svg", make_quest_healthymeal(), "HealthyMeal Pixel Quest Card"),
        ("data-science-projects.svg", make_quest_datascience(), "Data Science Projects Pixel Quest Card"),
    ]
    for filename, canvas, title in quest_specs:
        generated.append(canvas.save_svg(ASSETS / "projects" / filename, scale=3, title=title))

    # 4. Thematic RPG medallions (4)
    medallion_specs = [
        ("project-builder.svg", make_medallion_builder(), "Project Builder Thematic RPG Badge"),
        ("code-explorer.svg", make_medallion_explorer(), "Code Explorer Thematic RPG Badge"),
        ("problem-solver.svg", make_medallion_solver(), "Problem Solver Thematic RPG Badge"),
        ("continuous-learner.svg", make_medallion_learner(), "Continuous Learner Thematic RPG Badge"),
    ]
    for filename, canvas, title in medallion_specs:
        generated.append(canvas.save_svg(ASSETS / "achievements" / filename, scale=2, title=title))

    # 5. Interface / HUD elements (5)
    ui_specs = [
        ("hero-title.svg", make_hero_title(), "NOXSANS.EXE Retro RPG Profile Title"),
        ("divider.svg", make_divider(), "Pixel Section Divider"),
        ("status-hud.svg", make_status_hud(), "NoxSans RPG Player Focus HUD"),
        ("arcade-cabinet.svg", make_arcade_header(), "Pixel Arcade Contribution Log Header"),
        ("footer-transmission.svg", make_footer_transmission(), "NOXSANS.EXE End of Transmission Footer"),
    ]
    for filename, canvas, title in ui_specs:
        generated.append(canvas.save_svg(ASSETS / "interface" / filename, scale=3, title=title))

    print(f"Generated {len(generated)} SVG assets:")
    for path in generated:
        rel = path.relative_to(ROOT)
        print(f"  - {rel.as_posix()} ({path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
