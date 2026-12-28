"""Monochrome 16-bit palette and color math utilities for NOXSANS.EXE."""

from __future__ import annotations

# Core 6-color monochrome palette (from design direction)
OBSIDIAN = "#0B0B0D"
CHARCOAL = "#17171A"
GRAPHITE = "#29292E"
MID_GRAY = "#66666F"
SILVER = "#B8B8C0"
WHITE = "#F2F2F2"

# Neutral grayscale ramp for 16-bit shading, outlines, and dithering
INK_DEEP = "#111114"
SLATE_DARK = "#1F1F24"
STEEL_DARK = "#3A3A42"
ASH_MID = "#4F4F58"
PEWTER = "#8C8C96"
FROST = "#D8D8E0"

# Soft dark outline default matching JS generator tone
OUTLINE_SOFT = "#232024"
OUTLINE_BLACK = "#111114"

CORE_PALETTE = (OBSIDIAN, CHARCOAL, GRAPHITE, MID_GRAY, SILVER, WHITE)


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
