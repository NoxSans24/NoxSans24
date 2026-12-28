"""Midnight Slate + Sky Cyan 16-bit palette and color math utilities for NOXSANS.EXE."""

from __future__ import annotations

# Core Midnight Cyan UI & surface ramp (WCAG AAA verified for text)
OBSIDIAN = "#0B0B0F"
NIGHT_DEEP = "#0F1320"
CHARCOAL = "#141722"
NIGHT_MID = "#1B2133"
GRAPHITE = "#23283A"
STEEL_MID = "#343D56"
BORDER_HI = "#5A6482"
SILVER = "#C8D0E0"
WHITE = "#F5F7FA"

# Primary deliberate accent (Sky Cyan, matches NoxSans brand)
CYAN = "#38BDF8"
CYAN_LIGHT = "#7DD3FC"
CYAN_DIM = "#1D6F96"
CYAN_DEEP = "#123850"

# Scene-only warm lighting & foliage accents (used strictly inside 16-bit artwork)
AMBER = "#F5B971"
AMBER_MID = "#C4843F"
AMBER_DEEP = "#5E3B1B"
LEAF = "#5EEAD4"
LEAF_DARK = "#1E5E58"

# Backward-compatible neutral aliases used by sprite shading ramps
MID_GRAY = BORDER_HI
INK_DEEP = "#0E111A"
SLATE_DARK = "#181D2B"
STEEL_DARK = "#2B3247"
ASH_MID = "#444D68"
PEWTER = "#8C96B0"
FROST = "#E4EAF4"

OUTLINE_SOFT = "#1C2130"
OUTLINE_BLACK = "#0B0B0F"

# Skin / hair tones tuned to look crisp under cool midnight monitor light
SKIN_BASE = "#E8C3A4"
HAIR_DARK = "#151824"

CORE_PALETTE = (OBSIDIAN, CHARCOAL, GRAPHITE, BORDER_HI, SILVER, WHITE, CYAN)


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    """Convert #RGB or #RRGGBB hex string into (r, g, b) ints."""
    clean = hex_color.lstrip("#")
    if len(clean) == 3:
        clean = "".join(ch * 2 for ch in clean)
    value = int(clean, 16)
    return ((value >> 16) & 255, (value >> 8) & 255, value & 255)


def rgb_to_hex(r: int, g: int, b: int) -> str:
    """Convert (r, g, b) ints clamped to 0..255 into uppercase #RRGGBB."""
    def clamp(v: float) -> int:
        return max(0, min(255, int(round(v))))

    return f"#{clamp(r):02X}{clamp(g):02X}{clamp(b):02X}"


def shift_color(hex_color: str, amount: int) -> str:
    """Shift a hex color evenly across RGB channels (mirrors JS shiftColor)."""
    r, g, b = hex_to_rgb(hex_color)
    return rgb_to_hex(r + amount, g + amount, b + amount)


def derive_shades(base_hex: str) -> dict[str, str]:
    """Derive base, shadow, deep, and light tones (mirrors JS deriveShades)."""
    return {
        "base": base_hex.upper(),
        "shadow": shift_color(base_hex, -30),
        "deep": shift_color(base_hex, -52),
        "light": shift_color(base_hex, 28),
    }


def get_outline_color(outline_mode: str) -> str:
    """Return outline hex color for 'soft' or 'black' mode."""
    if outline_mode == "black":
        return OUTLINE_BLACK
    return OUTLINE_SOFT
