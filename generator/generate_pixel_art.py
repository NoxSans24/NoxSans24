"""Generate 32 cinematic 16-bit Midnight Cyan pixel-art SVGs for NOXSANS.EXE.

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
    AMBER,
    AMBER_DEEP,
    AMBER_MID,
    ASH_MID,
    BORDER_HI,
    CHARCOAL,
    CYAN,
    CYAN_DEEP,
    CYAN_DIM,
    CYAN_LIGHT,
    FROST,
    GRAPHITE,
    HAIR_DARK,
    INK_DEEP,
    LEAF,
    LEAF_DARK,
    NIGHT_DEEP,
    NIGHT_MID,
    OBSIDIAN,
    PEWTER,
    SILVER,
    SKIN_BASE,
    STEEL_DARK,
    STEEL_MID,
    WHITE,
)
from generator.pixel_engine import PixelCanvas, measure_text, save_animated_svg
from generator.sprite_generator import (
    draw_noxsans_portrait_to,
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
    c.draw_panel(0, 0, 32, 32, bg=CHARCOAL, border=STEEL_MID, accent_corner=CYAN_DIM)
    c.glow_oval(16, 16, 11, 11, NIGHT_MID, density=0.6)
    return c


def make_programming_weapons() -> PixelCanvas:
    c = _new_skill_slot()
    # Sleek pixel greatsword with cyan fuller edge
    c.line(8, 23, 22, 9, SILVER)
    c.line(9, 23, 23, 9, WHITE)
    c.line(8, 22, 22, 8, CYAN_LIGHT)
    c.rect(22, 7, 2, 2, WHITE)
    c.line(12, 19, 20, 11, CYAN)
    c.line(7, 17, 14, 24, BORDER_HI)
    c.line(8, 17, 14, 23, WHITE)
    c.px(7, 17, CYAN)
    c.px(14, 24, CYAN)
    c.line(6, 25, 9, 22, STEEL_MID)
    c.rect(5, 25, 2, 2, WHITE)
    # Code angle brackets
    c.px(7, 9, CYAN); c.px(6, 10, CYAN); c.px(7, 11, CYAN)
    c.px(24, 20, CYAN); c.px(25, 21, CYAN); c.px(24, 22, CYAN)
    return c


def make_web_equipment() -> PixelCanvas:
    c = _new_skill_slot()
    c.rect(4, 7, 24, 18, INK_DEEP)
    c.outline_rect(4, 7, 24, 18, SILVER)
    c.rect(4, 7, 24, 4, GRAPHITE)
    c.rect(4, 11, 24, 1, STEEL_MID)
    c.px(6, 9, CYAN); c.px(8, 9, WHITE); c.px(10, 9, BORDER_HI)
    c.rect(7, 14, 8, 8, NIGHT_MID)
    c.rect(7, 14, 8, 2, CYAN)
    c.rect(17, 14, 8, 2, WHITE)
    c.rect(17, 17, 8, 1, SILVER)
    c.rect(17, 19, 6, 1, BORDER_HI)
    c.rect(17, 21, 5, 1, CYAN_DIM)
    c.outline_rect(9, 17, 4, 4, CYAN_LIGHT)
    return c


def make_database_storage() -> PixelCanvas:
    c = _new_skill_slot()
    for tier, top_y in enumerate((6, 13, 20)):
        c.rect(7, top_y + 1, 18, 5, STEEL_DARK if tier == 1 else GRAPHITE)
        c.rect(7, top_y + 1, 3, 5, PEWTER)
        c.rect(22, top_y + 1, 3, 5, INK_DEEP)
        c.rect(9, top_y, 14, 1, WHITE if tier == 0 else SILVER)
        c.px(8, top_y + 1, SILVER); c.px(23, top_y + 1, SILVER)
        c.rect(8, top_y + 5, 16, 1, STEEL_MID)
        c.rect(9, top_y + 6, 14, 1, CYAN if tier == 2 else BORDER_HI)
        c.rect(18, top_y + 3, 2, 1, CYAN)
        c.px(21, top_y + 3, WHITE)
    c.rect(9, 7, 14, 2, CYAN_LIGHT)
    c.rect(11, 7, 10, 1, WHITE)
    return c


def make_data_science_lab() -> PixelCanvas:
    c = _new_skill_slot()
    c.rect(13, 5, 6, 2, WHITE)
    c.rect(14, 7, 4, 6, SILVER)
    c.rect(15, 7, 2, 6, CHARCOAL)
    for i in range(11):
        y = 13 + i
        half = 2 + int(i * 0.75)
        cx = 16
        c.px(cx - half, y, WHITE)
        c.px(cx + half, y, SILVER)
        c.rect(cx - half + 1, y, half * 2 - 1, 1, NIGHT_DEEP)
        if i >= 5:
            c.dither_rect(cx - half + 1, y, half * 2 - 1, 1, CYAN, CYAN_DIM, step=2)
    c.rect(7, 24, 18, 2, WHITE)
    c.rect(8, 23, 16, 1, CYAN_LIGHT)
    c.rect(14, 14, 2, 2, CYAN_LIGHT)
    c.px(18, 12, WHITE); c.px(15, 9, CYAN)
    c.rect(24, 16, 2, 4, SILVER)
    c.rect(27, 12, 2, 8, CYAN)
    c.rect(24, 21, 5, 1, BORDER_HI)
    return c


def make_design_tools() -> PixelCanvas:
    c = _new_skill_slot()
    c.rect(5, 5, 4, 1, BORDER_HI); c.rect(5, 5, 1, 4, BORDER_HI)
    c.rect(23, 5, 4, 1, BORDER_HI); c.rect(26, 5, 1, 4, BORDER_HI)
    c.rect(5, 26, 4, 1, BORDER_HI); c.rect(5, 23, 1, 4, BORDER_HI)
    c.rect(23, 26, 4, 1, BORDER_HI); c.rect(26, 23, 1, 4, BORDER_HI)
    c.line(8, 9, 20, 21, WHITE)
    c.line(9, 8, 21, 20, CYAN_LIGHT)
    for i in range(6):
        c.rect(10 + i, 10 + i, 4, 1, SILVER if i % 2 == 0 else FROST)
    c.rect(18, 18, 4, 4, WHITE)
    c.rect(21, 21, 3, 3, CYAN)
    c.px(23, 23, WHITE)
    c.px(17, 17, OBSIDIAN)
    c.rect(7, 19, 3, 3, CYAN)
    c.px(8, 20, OBSIDIAN)
    c.rect(19, 7, 3, 3, CYAN)
    c.px(20, 8, OBSIDIAN)
    c.line(10, 19, 19, 10, CYAN_DIM)
    return c


def make_deployment_equipment() -> PixelCanvas:
    c = _new_skill_slot()
    c.rect(6, 7, 15, 19, INK_DEEP)
    c.outline_rect(6, 7, 15, 19, SILVER)
    for row_y in (10, 15, 20):
        c.rect(8, row_y, 11, 3, GRAPHITE)
        c.rect(9, row_y + 1, 5, 1, BORDER_HI)
        c.px(16, row_y + 1, CYAN)
        c.px(18, row_y + 1, WHITE)
    c.rect(24, 11, 2, 9, CYAN)
    c.px(23, 12, CYAN_LIGHT); c.px(26, 12, CYAN_LIGHT)
    c.px(22, 13, WHITE); c.px(27, 13, WHITE)
    c.rect(11, 4, 5, 1, CYAN_DIM)
    c.rect(12, 5, 3, 1, CYAN)
    c.rect(23, 7, 4, 1, WHITE)
    c.px(22, 8, CYAN); c.px(27, 8, CYAN)
    return c


def make_hardware_networking() -> PixelCanvas:
    c = _new_skill_slot()
    for offset in (10, 14, 18, 22):
        c.rect(offset, 5, 1, 3, CYAN)
        c.rect(offset, 24, 1, 3, CYAN)
        c.rect(5, offset, 3, 1, SILVER)
        c.rect(24, offset, 3, 1, SILVER)
    c.rect(8, 8, 16, 16, INK_DEEP)
    c.outline_rect(8, 8, 16, 16, WHITE)
    c.outline_rect(10, 10, 12, 12, STEEL_MID)
    c.rect(13, 13, 6, 6, CYAN_DEEP)
    c.outline_rect(13, 13, 6, 6, CYAN)
    c.rect(15, 15, 2, 2, WHITE)
    c.px(10, 10, AMBER)
    return c


def make_gaming_platforms() -> PixelCanvas:
    c = _new_skill_slot()
    c.rect(6, 10, 20, 11, GRAPHITE)
    c.rect(4, 12, 24, 10, STEEL_DARK)
    c.rect(4, 19, 6, 5, GRAPHITE)
    c.rect(22, 19, 6, 5, GRAPHITE)
    c.rect(6, 9, 20, 1, WHITE)
    c.rect(4, 11, 2, 1, WHITE); c.rect(26, 11, 2, 1, WHITE)
    c.rect(10, 21, 12, 1, BORDER_HI)
    c.rect(4, 24, 6, 1, SILVER); c.rect(22, 24, 6, 1, SILVER)
    c.rect(3, 12, 1, 12, SILVER); c.rect(28, 12, 1, 12, SILVER)
    c.rect(9, 13, 2, 6, WHITE)
    c.rect(7, 15, 6, 2, WHITE)
    c.rect(9, 15, 2, 2, BORDER_HI)
    c.rect(14, 17, 2, 1, SILVER); c.rect(17, 17, 2, 1, SILVER)
    c.rect(21, 13, 2, 2, CYAN)
    c.rect(23, 15, 2, 2, WHITE)
    c.rect(19, 15, 2, 2, CYAN_LIGHT)
    c.rect(21, 17, 2, 2, AMBER)
    return c


# =========================================================================
# 2. FLAGSHIP HERO SCENE (280x92 @ 3x = 840x276, 4-frame subtle animation)
# =========================================================================

def _build_hero_frame(frame_idx: int) -> PixelCanvas:
    w, h = 280, 92
    c = PixelCanvas(w, h, bg=OBSIDIAN)

    # Full-bleed midnight sky with 4x4 Bayer ordered dithering
    c.bayer_gradient_rect(0, 0, w, h, (OBSIDIAN, NIGHT_DEEP, "#111A2E", NIGHT_MID))

    # Subtle outer panel bevel with thin cyan top highlight & corner brackets
    c.outline_rect(0, 0, w, h, STEEL_MID)
    c.rect(1, 1, w - 2, 1, CYAN_DIM)
    # Corner ticks
    for cx, cy in ((0, 0), (w - 4, 0), (0, h - 1), (w - 4, h - 1)):
        c.rect(cx, cy, 4, 1, CYAN)
    for cx, cy in ((0, 0), (w - 1, 0), (0, h - 4), (w - 1, h - 4)):
        c.rect(cx, cy, 1, 4, CYAN)

    # Right-side panoramic night window (city skyline + crescent moon)
    wx, wy, ww, wh = 166, 8, 104, 52
    c.rect(wx - 1, wy - 1, ww + 2, wh + 2, STEEL_MID)
    c.bayer_gradient_rect(wx, wy, ww, wh, ("#090D18", "#0E162B", "#162442", "#1C2E52"))

    # Twinkling stars
    stars = [
        (174, 14, 0), (186, 20, 1), (199, 13, 2), (214, 17, 3),
        (228, 12, 1), (242, 22, 0), (261, 14, 2), (206, 25, 3),
        (181, 29, 2), (235, 28, 0),
    ]
    for sx, sy, phase in stars:
        if (frame_idx + phase) % 4 == 0:
            c.px(sx, sy, CYAN_LIGHT)
            c.px(sx - 1, sy, NIGHT_MID)
            c.px(sx + 1, sy, NIGHT_MID)
        else:
            c.px(sx, sy, SILVER if phase % 2 == 0 else BORDER_HI)

    # Crescent moon
    c.oval(252, 21, 6, 6, FROST)
    c.oval(255, 19, 5, 5, "#0E162B")
    c.glow_oval(251, 21, 12, 10, CYAN_DEEP, density=0.45)

    # Far skyline layer
    far_buildings = [
        (166, 38, 14, 22), (180, 31, 11, 29), (192, 40, 16, 20),
        (209, 34, 13, 26), (223, 29, 12, 31), (236, 36, 15, 24),
        (252, 33, 18, 27),
    ]
    for bx, by, bw, bh in far_buildings:
        c.rect(bx, by, bw, bh, "#101626")
        for ly in range(by + 3, by + bh - 4, 4):
            for lx in range(bx + 2, bx + bw - 2, 4):
                if (lx * 7 + ly * 3) % 5 == 0:
                    c.rect(lx, ly, 2, 2, AMBER_MID if (lx + ly) % 2 == 0 else CYAN_DIM)

    # Near skyline layer
    near_buildings = [
        (170, 44, 16, 16), (188, 39, 15, 21), (206, 45, 20, 15),
        (229, 41, 14, 19), (245, 43, 23, 17),
    ]
    for bx, by, bw, bh in near_buildings:
        c.rect(bx, by, bw, bh, INK_DEEP)
        c.rect(bx, by, bw, 1, STEEL_MID)
        for ly in range(by + 3, wy + wh - 2, 4):
            for lx in range(bx + 2, bx + bw - 2, 4):
                if (lx * 3 + ly * 11) % 4 == 0:
                    c.rect(lx, ly, 2, 1, AMBER if (lx % 8 == 0) else CYAN)

    # Window mullions
    c.rect(wx + ww // 2, wy, 1, wh, STEEL_MID)
    c.rect(wx - 2, wy + wh, ww + 4, 2, BORDER_HI)

    # Floor & desk wall horizon
    c.rect(162, 60, 114, 31, "#10131F")
    c.rect(162, 60, 114, 1, GRAPHITE)

    # Warm desk lamp glow cone on right wall
    c.glow_oval(258, 56, 22, 18, AMBER_DEEP, density=0.65)
    # Cool dual-monitor cyan glow cone behind monitors
    c.glow_oval(216, 56, 30, 18, CYAN_DEEP, density=0.75)

    # Desk surface (wide workstation)
    c.rect(168, 69, 104, 3, STEEL_MID)
    c.rect(168, 69, 104, 1, BORDER_HI)
    c.rect(170, 72, 100, 19, "#0D101B")
    # Desk drawers/legs
    c.rect(172, 72, 4, 19, GRAPHITE)
    c.rect(264, 72, 4, 19, GRAPHITE)
    c.rect(240, 74, 22, 16, NIGHT_DEEP)
    c.outline_rect(240, 74, 22, 16, GRAPHITE)
    c.rect(248, 79, 6, 1, BORDER_HI)
    c.rect(248, 84, 6, 1, BORDER_HI)

    # Left potted plant on desk edge
    c.rect(171, 63, 7, 6, AMBER_MID)
    c.rect(170, 62, 9, 2, AMBER)
    c.rect(172, 57, 2, 5, LEAF_DARK)
    c.rect(175, 55, 2, 7, LEAF_DARK)
    c.px(171, 56, LEAF); c.px(173, 55, LEAF)
    c.px(175, 54, LEAF); c.px(177, 57, LEAF)

    # Dual monitors on desk with animated live code lines
    # Left angled monitor
    c.rect(182, 48, 22, 15, OBSIDIAN)
    c.outline_rect(182, 48, 22, 15, BORDER_HI)
    c.rect(184, 50, 18, 11, NIGHT_DEEP)
    left_lengths = [
        (6 + (frame_idx % 3) * 2, CYAN),
        (10 + ((frame_idx + 1) % 3) * 2, SILVER),
        (8 + ((frame_idx + 2) % 3) * 2, CYAN_LIGHT),
        (4 + (frame_idx % 4) * 2, BORDER_HI),
    ]
    for idx_l, (lw, lcol) in enumerate(left_lengths):
        c.rect(186, 52 + idx_l * 2, min(14, lw), 1, lcol)
    c.rect(191, 63, 4, 5, GRAPHITE)
    c.rect(187, 67, 12, 2, STEEL_MID)

    # Center main wide monitor
    c.rect(206, 44, 30, 19, OBSIDIAN)
    c.outline_rect(206, 44, 30, 19, WHITE)
    c.rect(208, 46, 26, 15, "#0D1829")
    main_bars = [
        (210, 48, 8 + (frame_idx % 4) * 2, CYAN),
        (210, 51, 14 + ((frame_idx + 1) % 4) * 2, WHITE),
        (212, 53, 10 + ((frame_idx + 2) % 4) * 2, CYAN_LIGHT),
        (212, 55, 6 + ((frame_idx + 3) % 3) * 3, AMBER),
        (210, 57, 12 + (frame_idx % 3) * 3, SILVER),
    ]
    for bx, by, bw, bcol in main_bars:
        c.rect(bx, by, min(22, bw), 1, bcol)
    # Tiny typing caret on active code line
    caret_row = 48 + (frame_idx % 4) * 3
    if caret_row <= 57:
        c.rect(230, caret_row, 2, 1, CYAN_LIGHT)
    c.rect(219, 63, 4, 5, STEEL_MID)
    c.rect(214, 67, 14, 2, BORDER_HI)

    # Keyboard + tiny mouse glow
    c.rect(202, 68, 22, 2, CYAN_DIM)
    c.rect(204, 68, 18, 1, SILVER)
    c.rect(227, 68, 4, 2, WHITE)

    # NoxSans developer silhouette/portrait seated in foreground facing monitors (back-side cozy coding hero)
    bob = 1 if frame_idx == 1 else 0
    # Chair back
    c.rect(202, 72 + bob, 18, 16, GRAPHITE)
    c.outline_rect(202, 72 + bob, 18, 16, STEEL_MID)
    # Character shoulders (hoodie) & subtle rim cyan light
    c.rect(204, 67 + bob, 14, 10, STEEL_DARK)
    c.rect(204, 67 + bob, 14, 1, CYAN_LIGHT)
    c.rect(206, 68 + bob, 10, 9, CHARCOAL)
    # Head (back 3/4 view with parted dark hair + rim cyan highlight)
    c.rect(205, 55 + bob, 12, 12, HAIR_DARK)
    c.rect(206, 54 + bob, 10, 2, HAIR_DARK)
    c.rect(206, 54 + bob, 10, 1, CYAN_DIM)
    c.px(204, 59 + bob, SKIN_BASE)
    c.px(217, 59 + bob, SKIN_BASE)
    # Side glasses arm peeking cleanly
    c.px(205, 60 + bob, CYAN_LIGHT)
    c.px(216, 60 + bob, CYAN_LIGHT)

    # Steaming coffee mug on desk right
    c.rect(240, 64, 5, 5, WHITE)
    c.rect(245, 65, 2, 3, SILVER)
    c.rect(241, 64, 3, 1, AMBER_MID)
    # Animated coffee steam wisps
    steam_shift = frame_idx % 2
    c.px(241 + steam_shift, 61, SILVER)
    c.px(243 - steam_shift, 59, BORDER_HI)
    c.px(242, 57 - steam_shift, SILVER)

    # Retro warm desk lamp on far right
    c.rect(256, 67, 10, 2, STEEL_MID)
    c.line(262, 66, 260, 56, BORDER_HI)
    c.rect(254, 52, 10, 4, AMBER_MID)
    c.rect(255, 55, 8, 2, AMBER)
    c.rect(256, 56, 6, 1, WHITE)

    # =======================================================
    # LEFT FOREGROUND: Clean Editorial RPG Title Lockup
    # =======================================================
    # Status telemetry eyebrow
    c.rect(14, 15, 4, 4, CYAN)
    c.px(15, 16, WHITE)
    c.draw_text("SYS // ONLINE   NOXSANS24", 22, 15, SILVER, scale=1, letter_spacing=1, compact=True)

    # Thin accent rule under telemetry
    c.rect(14, 23, 136, 1, GRAPHITE)
    c.rect(14, 23, 34, 1, CYAN)

    # Main 2x bold pixel title: NOXSANS.EXE
    title_text = "NOXSANS.EXE"
    title_w = c.draw_text(
        title_text,
        14,
        30,
        WHITE,
        scale=2,
        letter_spacing=1,
        shadow_color=OBSIDIAN,
    )
    # Blinking cyan block cursor beside title
    if frame_idx in (0, 1, 2):
        c.rect(14 + title_w + 4, 30, 5, 14, CYAN)

    # Crisp 2px cyan accent underline
    c.rect(14, 48, 92, 2, CYAN)
    c.rect(108, 48, 28, 2, STEEL_MID)
    c.rect(138, 48, 8, 2, AMBER)

    # Developer identity & role
    c.draw_text("MUHAMMAD IHSAN HANAFI", 14, 56, WHITE, scale=1, letter_spacing=1, compact=True)
    c.draw_text("SOFTWARE DEVELOPER // WEB / BACKEND", 14, 65, SILVER, scale=1, letter_spacing=1, compact=True)
    c.draw_text("ENGINEERING INTELLIGENCE,", 14, 76, CYAN_LIGHT, scale=1, letter_spacing=1, compact=True)
    c.draw_text("BUILDING POSSIBILITIES.", 14, 83, CYAN, scale=1, letter_spacing=1, compact=True)

    # Soft bottom scan floor
    c.rect(1, h - 2, w - 2, 1, NIGHT_DEEP)
    return c


def generate_hero_scene(out_path: Path, scale: int = 3) -> Path:
    frames = [_build_hero_frame(i) for i in range(6)]
    return save_animated_svg(
        frames,
        out_path,
        frame_durations_ms=[500, 500, 500, 500, 500, 500],
        scale=scale,
        title="NOXSANS.EXE 16-Bit Midnight Coding Scene",
        desc="Animated 6-frame 16-bit pixel-art hero scene featuring live coding monitors, twinkling stars, drifting coffee steam, and blinking cursor.",
    )


# =========================================================================
# 3. UNIFIED PROFILE + ACTIVE MISSIONS CARD (280x62 @ 3x = 840x186)
# =========================================================================

def _build_profile_card_frame(frame_idx: int) -> PixelCanvas:
    w, h = 280, 62
    c = PixelCanvas(w, h, bg=OBSIDIAN)
    c.draw_panel(0, 0, w, h, bg=CHARCOAL, border=STEEL_MID, accent_corner=CYAN, top_strip=CYAN_DEEP)

    # Left portrait housing
    c.draw_panel(6, 5, 52, 52, bg=NIGHT_DEEP, border=GRAPHITE, accent_corner=CYAN_DIM)
    c.glow_oval(32, 32, 18, 16, NIGHT_MID, density=0.65)
    bob = 1 if frame_idx == 1 else 0
    blink = frame_idx == 3
    draw_noxsans_portrait_to(c, 8, 7, pose="laptop", expression="calm", bob_y=bob, blink=blink)

    # Center RPG Dossier readout
    c.draw_text("PLAYER DOSSIER", 66, 7, CYAN, scale=1, letter_spacing=1, compact=True)
    c.rect(66, 14, 114, 1, GRAPHITE)
    c.rect(66, 14, 24, 1, CYAN)

    rows = [
        ("CLASS", "SOFTWARE DEVELOPER", WHITE),
        ("ROLE", "INFORMATICS STUDENT", SILVER),
        ("STACK", "WEB / BACKEND / DBMS", SILVER),
        ("FOCUS", "CYBERSEC / ROBOTICS", CYAN_LIGHT),
    ]
    for i, (key, val, vcol) in enumerate(rows):
        ry = 19 + i * 10
        c.draw_text(key, 66, ry, CYAN, scale=1, letter_spacing=1, compact=True)
        c.draw_text(val, 92, ry, vcol, scale=1, letter_spacing=1, compact=True)

    # Vertical separator
    c.rect(186, 8, 1, h - 16, GRAPHITE)
    c.px(186, 8, CYAN)
    c.px(186, h - 9, CYAN)

    # Right Active Missions panel
    c.draw_text("ACTIVE MISSIONS", 194, 7, AMBER, scale=1, letter_spacing=1, compact=True)
    c.rect(194, 14, 78, 1, GRAPHITE)
    c.rect(194, 14, 24, 1, AMBER)

    missions = ["GOLANG", "WEB DEV", "DBMS", "BACKEND"]
    for i, name in enumerate(missions):
        my = 19 + i * 10
        is_pulse = (frame_idx == i)
        caret_col = AMBER if is_pulse else CYAN
        c.draw_text(">", 194, my, caret_col, scale=1, letter_spacing=1, compact=True)
        c.draw_text(name, 200, my, WHITE if is_pulse else SILVER, scale=1, letter_spacing=1, compact=True)
        # Mini segmented progress bar
        for seg in range(4):
            sx = 250 + seg * 5
            scol = CYAN if seg < 3 else (AMBER if is_pulse else GRAPHITE)
            c.rect(sx, my + 1, 3, 3, scol)

    return c


def generate_profile_card(out_path: Path, scale: int = 3) -> Path:
    frames = [_build_profile_card_frame(i) for i in range(4)]
    return save_animated_svg(
        frames,
        out_path,
        frame_durations_ms=[900, 750, 900, 300],
        scale=scale,
        title="NoxSans RPG Player Profile and Active Missions",
        desc="Animated dossier card displaying role, interests, and active learning missions.",
    )


# =========================================================================
# 4. SELF-CONTAINED 16-BIT QUEST CARDS (160x96 @ 3x = 480x288)
# =========================================================================

def _new_quest_shell(
    title: str,
    subtitle: str,
    cta: str,
    tag: str,
    accent: str = CYAN,
) -> PixelCanvas:
    c = PixelCanvas(160, 96, bg=OBSIDIAN)
    c.draw_panel(0, 0, 160, 96, bg=NIGHT_DEEP, border=STEEL_MID, accent_corner=accent)
    # Scene sky viewport (top 58px)
    c.bayer_gradient_rect(2, 2, 156, 56, (OBSIDIAN, "#0E1424", NIGHT_MID))
    # Subtle corner tag inside artwork top-left
    tag_w = measure_text(tag, scale=1, letter_spacing=1, compact=True) + 6
    c.rect(5, 5, tag_w, 9, OBSIDIAN)
    c.outline_rect(5, 5, tag_w, 9, accent)
    c.draw_text(tag, 8, 7, WHITE, scale=1, letter_spacing=1, compact=True)

    # Bottom info footer (y=58..94)
    c.rect(1, 58, 158, 37, "#0D111C")
    c.rect(1, 58, 158, 1, GRAPHITE)
    c.rect(1, 58, 28, 1, accent)

    c.draw_text(title, 8, 65, WHITE, scale=1, letter_spacing=1, compact=False)
    c.draw_text(subtitle, 8, 78, SILVER, scale=1, letter_spacing=1, compact=True)

    # Right action cue
    cta_w = measure_text(cta, scale=1, letter_spacing=1, compact=True)
    c.draw_text(cta, 152 - cta_w, 78, accent, scale=1, letter_spacing=1, compact=True)
    return c


def make_quest_healthymeal() -> PixelCanvas:
    c = _new_quest_shell("HEALTHYMEAL", "HTML // FRONT-END", "REPO >", "QUEST 01", accent=LEAF)
    # Cozy warm + mint studio table
    c.rect(2, 46, 156, 12, "#151D2C")
    c.rect(2, 46, 156, 1, STEEL_MID)
    c.glow_oval(58, 36, 30, 18, LEAF_DARK, density=0.6)
    c.glow_oval(118, 34, 22, 14, CYAN_DEEP, density=0.5)

    # Large bento plate
    c.rect(24, 18, 64, 34, OBSIDIAN)
    c.outline_rect(24, 18, 64, 34, SILVER)
    c.rect(56, 18, 1, 34, STEEL_MID)
    c.rect(56, 35, 32, 1, STEEL_MID)
    # Bowl with fresh mint leaf
    c.oval(40, 35, 11, 11, GRAPHITE)
    c.oval(40, 35, 9, 9, SILVER)
    c.oval(40, 35, 7, 7, NIGHT_DEEP)
    c.oval(40, 35, 5, 3, LEAF)
    c.line(36, 37, 44, 33, LEAF_DARK)
    c.px(42, 34, WHITE)
    # Warm grain bars & berries
    for i in range(4):
        c.rect(60 + i * 6, 22, 4, 9, AMBER if i % 2 == 0 else AMBER_MID)
    c.oval(64, 43, 3, 3, CYAN_LIGHT)
    c.oval(76, 43, 3, 3, AMBER)
    c.px(63, 42, WHITE); c.px(75, 42, WHITE)

    # Nutrition meter panel on right
    c.rect(98, 16, 52, 36, INK_DEEP)
    c.outline_rect(98, 16, 52, 36, STEEL_MID)
    bars = [("VIT", 6, LEAF), ("PRO", 5, CYAN), ("BAL", 7, AMBER)]
    for idx, (lbl, fill, bcol) in enumerate(bars):
        by = 20 + idx * 10
        c.draw_text(lbl, 102, by, WHITE, scale=1, letter_spacing=1, compact=True)
        for seg in range(7):
            sx = 118 + seg * 4
            c.rect(sx, by + 1, 3, 4, bcol if seg < fill else GRAPHITE)
    return c


def make_quest_datascience() -> PixelCanvas:
    c = _new_quest_shell("STUDENT PREDICT", "PYTHON // DATA SCIENCE", "REPO >", "QUEST 02", accent=CYAN)
    c.rect(2, 48, 156, 10, "#101626")
    c.glow_oval(80, 32, 48, 20, CYAN_DEEP, density=0.6)

    # Wide CRT analytics display
    c.rect(20, 15, 120, 37, OBSIDIAN)
    c.outline_rect(20, 15, 120, 37, SILVER)
    c.rect(23, 18, 114, 31, "#0B1526")
    # Grid lines
    for gy in (24, 31, 38, 45):
        c.rect(26, gy, 56, 1, "#182640")
    # Histogram bars
    heights = (8, 13, 10, 19, 15, 24, 21)
    for idx, bh in enumerate(heights):
        bx = 28 + idx * 8
        col = CYAN if idx in (3, 5) else STEEL_MID
        c.rect(bx, 46 - bh, 5, bh, col)
        c.rect(bx, 46 - bh, 5, 1, CYAN_LIGHT if idx in (3, 5) else SILVER)
    # Trend plot on right
    c.rect(86, 19, 1, 28, GRAPHITE)
    pts = [(92, 42), (101, 35), (110, 38), (119, 26), (129, 21)]
    for i in range(len(pts) - 1):
        c.line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], CYAN)
    for px, py in pts:
        c.rect(px - 1, py - 1, 3, 3, WHITE)
    # Warm amber outlier scatter points
    for sx, sy in ((95, 29), (106, 24), (115, 41), (125, 33)):
        c.rect(sx, sy, 2, 2, AMBER)
    c.rect(26, 46, 106, 1, SILVER)
    c.rect(72, 52, 16, 3, STEEL_MID)
    return c


def make_quest_library() -> PixelCanvas:
    c = _new_quest_shell("LIBRARY SYSTEM", "ARCHIVE QUEST SLOT", "EXPLORE >", "QUEST 03", accent=AMBER)
    c.rect(2, 48, 156, 10, "#151624")
    c.rect(2, 48, 156, 1, GRAPHITE)
    c.glow_oval(42, 32, 26, 18, AMBER_DEEP, density=0.65)
    c.glow_oval(112, 34, 24, 15, CYAN_DEEP, density=0.55)

    # Tall cozy bookshelves
    for sx in (16, 48):
        c.rect(sx, 16, 28, 36, "#171420")
        c.outline_rect(sx, 16, 28, 36, STEEL_MID)
        for ry in (19, 28, 37, 46):
            c.rect(sx + 1, ry + 5, 26, 1, AMBER_MID)
            bx = sx + 2
            cols = (AMBER, SILVER, CYAN_DIM, WHITE, AMBER_MID, PEWTER, CYAN)
            for idx, bw in enumerate((3, 2, 3, 2, 3, 3, 2)):
                bh = 4 + (idx % 2)
                c.rect(bx, ry + (5 - bh), bw, bh, cols[(idx + sx) % len(cols)])
                bx += bw + 1

    # Desk with glowing cyan catalog monitor
    c.rect(86, 41, 58, 3, AMBER_MID)
    c.rect(86, 41, 58, 1, AMBER)
    c.rect(90, 44, 4, 8, GRAPHITE)
    c.rect(136, 44, 4, 8, GRAPHITE)
    c.rect(94, 21, 34, 18, OBSIDIAN)
    c.outline_rect(94, 21, 34, 18, WHITE)
    c.rect(96, 23, 30, 14, "#0C1829")
    c.rect(98, 25, 16, 1, CYAN)
    c.rect(98, 28, 24, 1, SILVER)
    c.rect(98, 31, 18, 1, CYAN_LIGHT)
    c.rect(98, 34, 12, 1, BORDER_HI)
    c.rect(109, 39, 4, 2, STEEL_MID)
    # Book stack
    c.rect(132, 35, 10, 6, AMBER_MID)
    c.rect(133, 36, 8, 1, WHITE)
    c.rect(133, 38, 8, 1, NIGHT_DEEP)
    return c


def make_quest_pos() -> PixelCanvas:
    c = _new_quest_shell("POS RUMAH MAKAN", "COMMERCE QUEST SLOT", "EXPLORE >", "QUEST 04", accent=AMBER)
    c.rect(2, 46, 156, 12, "#191522")
    c.rect(2, 46, 156, 2, AMBER_MID)
    c.rect(2, 46, 156, 1, AMBER)
    c.glow_oval(48, 32, 26, 18, CYAN_DEEP, density=0.65)
    c.glow_oval(114, 34, 26, 16, AMBER_DEEP, density=0.65)

    # POS terminal
    c.rect(24, 21, 44, 25, OBSIDIAN)
    c.outline_rect(24, 21, 44, 25, SILVER)
    c.rect(27, 24, 38, 12, "#0D1A2B")
    c.outline_rect(27, 24, 38, 12, CYAN_DIM)
    c.draw_text("ORDER", 30, 27, CYAN, scale=1, letter_spacing=1, compact=True)
    c.rect(30, 33, 16, 1, SILVER)
    c.rect(52, 33, 9, 1, AMBER)
    # Keypad
    for ky in range(2):
        for kx in range(6):
            c.rect(28 + kx * 6, 38 + ky * 3, 4, 2, CYAN_DIM if (kx == 5) else STEEL_MID)
    # Receipt roll
    c.rect(52, 12, 13, 10, WHITE)
    c.rect(54, 14, 9, 1, GRAPHITE)
    c.rect(54, 16, 7, 1, BORDER_HI)
    c.rect(54, 18, 9, 1, GRAPHITE)

    # Steaming warm meal bowl
    c.oval(112, 40, 17, 6, SILVER)
    c.rect(95, 37, 34, 3, AMBER_MID)
    c.rect(96, 38, 32, 2, AMBER)
    c.oval(112, 37, 16, 3, FROST)
    c.rect(101, 43, 22, 3, STEEL_MID)
    c.line(106, 36, 124, 19, AMBER)
    c.line(110, 36, 128, 21, WHITE)
    # Steam wisps
    for sx, sy in ((101, 29), (108, 25), (115, 29)):
        c.line(sx, sy, sx, sy - 5, SILVER)
        c.px(sx + 1, sy - 3, WHITE)
    return c


# =========================================================================
# 5. THEMATIC RPG MEDALLIONS (48x48 @ 2x = 96x96)
# =========================================================================

def _new_medallion(accent: str) -> PixelCanvas:
    c = PixelCanvas(48, 48, bg=OBSIDIAN)
    c.oval(24, 24, 20, 20, STEEL_MID)
    c.oval(24, 24, 18, 18, accent)
    c.oval(24, 24, 16, 16, OBSIDIAN)
    c.oval(24, 24, 14, 14, CHARCOAL)
    c.glow_oval(24, 24, 12, 12, NIGHT_MID, density=0.65)
    for rx, ry in ((24, 6), (24, 42), (6, 24), (42, 24)):
        c.rect(rx - 1, ry - 1, 2, 2, OBSIDIAN)
        c.px(rx, ry, WHITE)
    return c


def make_medallion_builder() -> PixelCanvas:
    c = _new_medallion(CYAN)
    c.rect(14, 29, 20, 4, SILVER)
    c.rect(17, 26, 14, 3, PEWTER)
    c.rect(12, 22, 24, 4, WHITE)
    c.rect(10, 22, 3, 2, CYAN_LIGHT)
    c.rect(35, 22, 3, 2, CYAN_LIGHT)
    c.line(23, 19, 31, 11, SILVER)
    c.rect(18, 12, 7, 5, AMBER)
    c.rect(19, 13, 5, 3, AMBER_MID)
    return c


def make_medallion_explorer() -> PixelCanvas:
    c = _new_medallion(CYAN_LIGHT)
    c.oval(24, 24, 10, 10, SILVER)
    c.oval(24, 24, 8, 8, CHARCOAL)
    c.line(24, 13, 24, 35, WHITE)
    c.line(13, 24, 35, 24, WHITE)
    c.line(17, 17, 31, 31, STEEL_MID)
    c.line(31, 17, 17, 31, STEEL_MID)
    c.rect(22, 22, 5, 5, WHITE)
    c.px(24, 24, OBSIDIAN)
    c.rect(27, 17, 3, 3, CYAN)
    c.line(25, 23, 29, 19, CYAN_LIGHT)
    return c


def make_medallion_solver() -> PixelCanvas:
    c = _new_medallion(AMBER)
    c.oval(18, 21, 5, 5, WHITE)
    c.oval(18, 21, 2, 2, CHARCOAL)
    c.rect(22, 20, 13, 3, WHITE)
    c.rect(29, 23, 2, 4, AMBER)
    c.rect(33, 23, 2, 5, AMBER)
    c.oval(17, 31, 3, 3, CYAN)
    c.px(17, 31, OBSIDIAN)
    for gx, gy in ((17, 27), (17, 35), (13, 31), (21, 31)):
        c.px(gx, gy, CYAN_LIGHT)
    return c


def make_medallion_learner() -> PixelCanvas:
    c = _new_medallion(LEAF)
    c.rect(13, 22, 10, 12, WHITE)
    c.rect(25, 22, 10, 12, FROST)
    c.rect(23, 22, 2, 12, STEEL_MID)
    c.rect(15, 25, 6, 1, GRAPHITE)
    c.rect(15, 28, 6, 1, GRAPHITE)
    c.rect(27, 25, 6, 1, GRAPHITE)
    c.rect(27, 28, 6, 1, GRAPHITE)
    c.line(19, 19, 24, 14, LEAF)
    c.line(29, 19, 24, 14, LEAF)
    c.line(19, 18, 24, 13, WHITE)
    c.line(29, 18, 24, 13, WHITE)
    return c


# =========================================================================
# 6. PIXEL SOCIAL BUTTONS (108x22 @ 2x = 216x44)
# =========================================================================

def _make_social_btn(label: str, icon_kind: str, accent: str = CYAN) -> PixelCanvas:
    w, h = 108, 22
    c = PixelCanvas(w, h, bg=OBSIDIAN)
    c.draw_panel(0, 0, w, h, bg=CHARCOAL, border=STEEL_MID, top_strip=GRAPHITE)
    # Left crisp accent bar + icon pocket
    c.rect(1, 3, 2, h - 6, accent)
    c.rect(7, 6, 10, 10, NIGHT_DEEP)
    c.outline_rect(7, 6, 10, 10, GRAPHITE)

    ix, iy = 8, 7
    if icon_kind == "github":
        c.oval(ix + 3.5, iy + 4, 3, 3, WHITE)
        c.px(ix + 1, iy + 1, WHITE); c.px(ix + 6, iy + 1, WHITE)
        c.px(ix + 2, iy + 4, OBSIDIAN); c.px(ix + 5, iy + 4, OBSIDIAN)
    elif icon_kind == "linkedin":
        c.rect(ix + 1, iy + 1, 2, 1, CYAN)
        c.rect(ix + 1, iy + 3, 2, 4, WHITE)
        c.rect(ix + 4, iy + 3, 3, 1, WHITE)
        c.rect(ix + 4, iy + 4, 1, 3, WHITE)
        c.rect(ix + 6, iy + 4, 1, 3, WHITE)
    elif icon_kind == "discord":
        c.rect(ix + 1, iy + 2, 6, 4, CYAN_LIGHT)
        c.rect(ix + 1, iy + 6, 2, 1, CYAN_LIGHT)
        c.rect(ix + 5, iy + 6, 2, 1, CYAN_LIGHT)
        c.px(ix + 2, iy + 4, OBSIDIAN); c.px(ix + 5, iy + 4, OBSIDIAN)
    elif icon_kind == "instagram":
        c.outline_rect(ix + 1, iy + 1, 6, 6, WHITE)
        c.rect(ix + 3, iy + 3, 2, 2, AMBER)
        c.px(ix + 6, iy + 2, CYAN)
    elif icon_kind == "tiktok":
        c.rect(ix + 4, iy + 1, 1, 5, WHITE)
        c.rect(ix + 5, iy + 1, 2, 2, CYAN)
        c.rect(ix + 2, iy + 5, 3, 2, WHITE)
    elif icon_kind == "email":
        c.outline_rect(ix, iy + 1, 8, 6, WHITE)
        c.line(ix + 1, iy + 2, ix + 3, iy + 4, CYAN)
        c.line(ix + 6, iy + 2, ix + 4, iy + 4, CYAN)

    tw = measure_text(label, scale=1, letter_spacing=1, compact=False)
    tx = 22 + (w - 26 - tw) // 2
    c.draw_text(label, tx, 8, WHITE, scale=1, letter_spacing=1, compact=False)
    return c


# =========================================================================
# 7. SLIM INTERFACE ELEMENTS (assets/interface/)
# =========================================================================

def make_divider() -> PixelCanvas:
    w, h = 280, 6
    c = PixelCanvas(w, h, bg=OBSIDIAN)
    c.rect(4, 3, 126, 1, GRAPHITE)
    c.rect(150, 3, 126, 1, GRAPHITE)
    c.rect(120, 3, 12, 1, CYAN_DIM)
    c.rect(148, 3, 12, 1, CYAN_DIM)
    c.rect(138, 1, 4, 5, CYAN)
    c.rect(137, 2, 6, 3, CYAN_LIGHT)
    c.rect(139, 2, 2, 3, WHITE)
    return c


def make_status_hud() -> PixelCanvas:
    # Refreshed Midnight Cyan version (for standalone reuse)
    w, h = 280, 56
    c = PixelCanvas(w, h, bg=OBSIDIAN)
    c.draw_panel(0, 0, w, h, bg=CHARCOAL, border=STEEL_MID, accent_corner=CYAN)
    c.rect(2, 2, w - 4, 11, NIGHT_DEEP)
    c.rect(2, 13, w - 4, 1, GRAPHITE)
    c.draw_text("CLASS: SOFTWARE DEVELOPER", 8, 5, WHITE, scale=1, letter_spacing=1, compact=True)
    c.draw_text("THEME: MIDNIGHT CYAN", 190, 5, CYAN, scale=1, letter_spacing=1, compact=True)
    c.draw_panel(10, 20, 22, 26, bg=NIGHT_DEEP, border=CYAN_DIM, accent_corner=CYAN)
    c.draw_text("NX", 18, 30, WHITE, scale=1, letter_spacing=1, compact=True)
    bars = [
        (44, 21, "WEB DEV", 8, CYAN),
        (164, 21, "BACKEND", 8, CYAN),
        (44, 37, "DATABASE", 7, CYAN_LIGHT),
        (164, 37, "SECURITY", 6, AMBER),
    ]
    for bx, by, label, filled, bcol in bars:
        c.draw_text(label, bx, by, WHITE, scale=1, letter_spacing=1, compact=True)
        for seg in range(10):
            sx = bx + seg * 10
            c.rect(sx, by + 7, 8, 4, bcol if seg < filled else GRAPHITE)
            if seg < filled:
                c.rect(sx, by + 7, 8, 1, WHITE)
    return c


def generate_arcade_header(out_path: Path, scale: int = 3) -> Path:
    w, h = 280, 18
    frames: list[PixelCanvas] = []
    for f in range(4):
        c = PixelCanvas(w, h, bg=OBSIDIAN)
        c.draw_panel(0, 0, w, h, bg=CHARCOAL, border=STEEL_MID, accent_corner=CYAN)
        # Left chomping amber Pac-man advancing slightly toward pulsing pellets
        px = 12 + (f if f < 3 else 1)
        c.oval(px, 9, 4, 4, AMBER)
        if f % 2 == 0:
            c.rect(px + 1, 8, 4, 2, CHARCOAL)
            c.rect(px + 2, 7, 3, 4, CHARCOAL)
        else:
            c.rect(px + 1, 9, 4, 1, CHARCOAL)
        c.px(px + 1, 6, OBSIDIAN)
        c.rect(22, 8, 2, 2, WHITE if f % 2 == 0 else CYAN_DIM)
        c.rect(27, 8, 2, 2, CYAN_DIM if f % 2 == 0 else WHITE)
        c.draw_text_centered(
            "PIXEL ARCADE // LIVE CONTRIBUTION RUNS",
            y=7,
            color=WHITE,
            scale=1,
            letter_spacing=1,
            compact=True,
        )
        # Right gliding 4-segment cyan pixel snake
        sx = 244 + (f if f < 3 else 1)
        c.rect(sx, 8, 4, 2, CYAN_DIM)
        c.rect(sx + 5, 8, 4, 2, CYAN)
        c.rect(sx + 10, 8, 4, 2, CYAN_LIGHT)
        c.rect(sx + 15, 7, 4, 4, WHITE)
        c.px(sx + 17, 8, OBSIDIAN)
        # Snack dot ahead of snake
        c.rect(269, 8, 2, 2, AMBER if f % 2 == 0 else CYAN)
        frames.append(c)

    return save_animated_svg(
        frames,
        out_path,
        frame_durations_ms=[380, 380, 380, 380],
        scale=scale,
        title="Pixel Arcade Live Contribution Runs Header",
        desc="Animated 4-frame arcade header featuring a chomping Pac-man and gliding cyan snake.",
    )


def generate_footer_transmission(out_path: Path, scale: int = 3) -> Path:
    w, h = 280, 32
    frames: list[PixelCanvas] = []
    for f in range(4):
        c = PixelCanvas(w, h, bg=OBSIDIAN)
        c.draw_panel(0, 0, w, h, bg=CHARCOAL, border=STEEL_MID, accent_corner=CYAN, top_strip=CYAN_DEEP)
        active_bars = (f % 4) + 1
        for idx, bh in enumerate((3, 5, 7, 9)):
            lit = idx < active_bars
            col = WHITE if (idx == active_bars - 1) else (CYAN if lit else GRAPHITE)
            c.rect(12 + idx * 4, 15 - bh, 2, bh, col)
            c.rect(w - 14 - idx * 4, 15 - bh, 2, bh, col)
        c.draw_text_centered("NOXSANS.EXE // END OF TRANSMISSION", y=7, color=WHITE, scale=1, letter_spacing=1, compact=True)
        c.rect(60, 15, w - 120, 1, GRAPHITE)
        c.rect(120, 15, 40, 1, CYAN if f % 2 == 0 else CYAN_LIGHT)
        c.draw_text_centered(
            "ENGINEERING INTELLIGENCE, BUILDING POSSIBILITIES.",
            y=20,
            color=CYAN_LIGHT,
            scale=1,
            letter_spacing=1,
            compact=True,
        )
        frames.append(c)

    return save_animated_svg(
        frames,
        out_path,
        frame_durations_ms=[550, 550, 550, 550],
        scale=scale,
        title="NOXSANS.EXE End of Transmission Footer",
        desc="Animated footer with pulsing cyan transmission signal bars.",
    )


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

    # 3. Project quest cards (4)
    quest_specs = [
        ("healthymeal.svg", make_quest_healthymeal(), "HealthyMeal Pixel Quest Card"),
        ("data-science-projects.svg", make_quest_datascience(), "Student Prediction and Data Science Quest Card"),
        ("library-management.svg", make_quest_library(), "Library Management System Pixel Quest Card"),
        ("pos-rumah-makan.svg", make_quest_pos(), "POS Rumah Makan Pixel Quest Card"),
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

    # 5. Interface scenes, HUD & 6 pixel social buttons (11 new/updated; remove obsolete hero-title if unused -> keep hero-title.svg refreshed too? Better keep hero-scene + remove nothing or refresh hero-title cleanly!)
    generated.append(generate_hero_scene(ASSETS / "interface" / "hero-scene.svg", scale=3))
    generated.append(generate_profile_card(ASSETS / "interface" / "profile-card.svg", scale=3))
    generated.append(make_divider().save_svg(ASSETS / "interface" / "divider.svg", scale=3, title="Pixel Section Divider"))
    generated.append(make_status_hud().save_svg(ASSETS / "interface" / "status-hud.svg", scale=3, title="NoxSans RPG Player Focus HUD"))
    generated.append(generate_arcade_header(ASSETS / "interface" / "arcade-cabinet.svg", scale=3))
    generated.append(generate_footer_transmission(ASSETS / "interface" / "footer-transmission.svg", scale=3))

    btn_specs = [
        ("btn-github.svg", "GITHUB", "github", CYAN),
        ("btn-linkedin.svg", "LINKEDIN", "linkedin", CYAN_LIGHT),
        ("btn-discord.svg", "DISCORD", "discord", CYAN),
        ("btn-instagram.svg", "INSTAGRAM", "instagram", AMBER),
        ("btn-tiktok.svg", "TIKTOK", "tiktok", CYAN_LIGHT),
        ("btn-email.svg", "EMAIL", "email", AMBER),
    ]
    for filename, label, kind, accent in btn_specs:
        generated.append(
            _make_social_btn(label, kind, accent).save_svg(
                ASSETS / "interface" / filename,
                scale=2,
                title=f"{label} Pixel Link Button",
            )
        )

    print(f"Generated {len(generated)} SVG assets:")
    for path in generated:
        rel = path.relative_to(ROOT)
        print(f"  - {rel.as_posix()} ({path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
