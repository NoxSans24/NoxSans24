"""Coordinate-based pixel buffer, 5x7 bitmap font, and crisp-edge SVG exporter."""

from __future__ import annotations

from html import escape
from pathlib import Path
from typing import Iterable, Sequence

# 5x7 crisp bitmap font (5 columns wide, 7 rows tall)
PIXEL_FONT_5X7: dict[str, tuple[str, ...]] = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01111", "10000", "10000", "10000", "10000", "10000", "01111"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01111", "10000", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("11111", "00100", "00100", "00100", "00100", "00100", "11111"),
    "J": ("00111", "00010", "00010", "00010", "10010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11110", "00001", "00001", "01110", "00001", "00001", "11110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "10000", "11110", "00001", "00001", "11110"),
    "6": ("01110", "10000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00001", "01110"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "-": ("00000", "00000", "00000", "11111", "00000", "00000", "00000"),
    "_": ("00000", "00000", "00000", "00000", "00000", "00000", "11111"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "[": ("01110", "01000", "01000", "01000", "01000", "01000", "01110"),
    "]": ("01110", "00010", "00010", "00010", "00010", "00010", "01110"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "#": ("01010", "11111", "01010", "01010", "11111", "01010", "00000"),
    "<": ("00010", "00100", "01000", "10000", "01000", "00100", "00010"),
    ">": ("01000", "00100", "00010", "00001", "00010", "00100", "01000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "00000", "00000", "00000", "00000", "00000"),
    "|": ("00100", "00100", "00100", "00100", "00100", "00100", "00100"),
}


# Compact 3x5 pixel font for tiny labels inside sprite sheets and quest tags
PIXEL_FONT_3X5: dict[str, tuple[str, ...]] = {
    "A": ("010", "101", "111", "101", "101"),
    "B": ("110", "101", "110", "101", "110"),
    "C": ("011", "100", "100", "100", "011"),
    "D": ("110", "101", "101", "101", "110"),
    "E": ("111", "100", "110", "100", "111"),
    "F": ("111", "100", "110", "100", "100"),
    "G": ("011", "100", "101", "101", "011"),
    "H": ("101", "101", "111", "101", "101"),
    "I": ("111", "010", "010", "010", "111"),
    "J": ("001", "001", "001", "101", "010"),
    "K": ("101", "101", "110", "101", "101"),
    "L": ("100", "100", "100", "100", "111"),
    "M": ("101", "111", "111", "101", "101"),
    "N": ("110", "101", "101", "101", "101"),
    "O": ("010", "101", "101", "101", "010"),
    "P": ("110", "101", "110", "100", "100"),
    "Q": ("010", "101", "101", "111", "011"),
    "R": ("110", "101", "110", "101", "101"),
    "S": ("011", "100", "010", "001", "110"),
    "T": ("111", "010", "010", "010", "010"),
    "U": ("101", "101", "101", "101", "111"),
    "V": ("101", "101", "101", "101", "010"),
    "W": ("101", "101", "111", "111", "101"),
    "X": ("101", "101", "010", "101", "101"),
    "Y": ("101", "101", "010", "010", "010"),
    "Z": ("111", "001", "010", "100", "111"),
    "0": ("111", "101", "101", "101", "111"),
    "1": ("010", "110", "010", "010", "111"),
    "2": ("111", "001", "111", "100", "111"),
    "3": ("111", "001", "111", "001", "111"),
    "4": ("101", "101", "111", "001", "001"),
    "5": ("111", "100", "111", "001", "111"),
    "6": ("111", "100", "111", "101", "111"),
    "7": ("111", "001", "010", "010", "010"),
    "8": ("111", "101", "111", "101", "111"),
    "9": ("111", "101", "111", "001", "111"),
    " ": ("000", "000", "000", "000", "000"),
    ".": ("000", "000", "000", "000", "010"),
    ":": ("000", "010", "000", "010", "000"),
    "/": ("001", "001", "010", "100", "100"),
    "-": ("000", "000", "111", "000", "000"),
    "_": ("000", "000", "000", "000", "111"),
    "!": ("010", "010", "010", "000", "010"),
    "?": ("110", "001", "010", "000", "010"),
    "+": ("000", "010", "111", "010", "000"),
    "[": ("110", "100", "100", "100", "110"),
    "]": ("011", "001", "001", "001", "011"),
    "<": ("001", "010", "100", "010", "001"),
    ">": ("100", "010", "001", "010", "100"),
    ",": ("000", "000", "000", "010", "100"),
    "&": ("010", "101", "010", "101", "011"),
}


def measure_text(
    text: str,
    scale: int = 1,
    letter_spacing: int = 1,
    compact: bool = False,
) -> int:
    """Measure pixel width of rendered bitmap text."""
    if not text:
        return 0
    glyph_w = 3 if compact else 5
    return len(text) * (glyph_w + letter_spacing) * scale - letter_spacing * scale


class PixelCanvas:
    """Integer-coordinate pixel canvas with crisp-edge RLE SVG export."""

    def __init__(self, width: int, height: int, bg: str | None = None) -> None:
        self.width = int(width)
        self.height = int(height)
        self.grid: list[list[str | None]] = [
            [bg for _ in range(self.width)] for _ in range(self.height)
        ]

    def px(self, x: int, y: int, color: str | None) -> None:
        if not color:
            return
        ix, iy = int(x), int(y)
        if 0 <= ix < self.width and 0 <= iy < self.height:
            self.grid[iy][ix] = color

    def rect(self, x: int, y: int, w: int, h: int, color: str | None) -> None:
        if not color or w <= 0 or h <= 0:
            return
        x0 = max(0, int(x))
        y0 = max(0, int(y))
        x1 = min(self.width, int(x) + int(w))
        y1 = min(self.height, int(y) + int(h))
        for py in range(y0, y1):
            row = self.grid[py]
            for px in range(x0, x1):
                row[px] = color

    def outline_rect(
        self, x: int, y: int, w: int, h: int, color: str, thickness: int = 1
    ) -> None:
        t = max(1, int(thickness))
        self.rect(x, y, w, t, color)
        self.rect(x, y + h - t, w, t, color)
        self.rect(x, y, t, h, color)
        self.rect(x + w - t, y, t, h, color)

    def line(self, x0: int, y0: int, x1: int, y1: int, color: str) -> None:
        x0, y0 = round(x0), round(y0)
        x1, y1 = round(x1), round(y1)
        dx = abs(x1 - x0)
        dy = abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        while True:
            self.px(x0, y0, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

    def oval(self, cx: float, cy: float, rx: float, ry: float, color: str) -> None:
        if rx <= 0 or ry <= 0:
            return
        y_start = int(cy - ry)
        y_end = int(cy + ry) + 1
        x_start = int(cx - rx)
        x_end = int(cx + rx) + 1
        for y in range(y_start, y_end):
            for x in range(x_start, x_end):
                nx = (x - cx) / rx
                ny = (y - cy) / ry
                if nx * nx + ny * ny <= 1.0:
                    self.px(x, y, color)

    def dither_rect(
        self,
        x: int,
        y: int,
        w: int,
        h: int,
        c1: str | None,
        c2: str | None,
        step: int = 2,
    ) -> None:
        """Fill rectangle with 16-bit checkerboard dithering."""
        for py in range(int(y), int(y + h)):
            for px in range(int(x), int(x + w)):
                use_c1 = ((px // 1) + (py // 1)) % step == 0
                color = c1 if use_c1 else c2
                if color:
                    self.px(px, py, color)

    def blit(self, other: PixelCanvas, ox: int = 0, oy: int = 0) -> None:
        """Composite another PixelCanvas on top respecting transparency."""
        for sy in range(other.height):
            ty = int(oy) + sy
            if ty < 0 or ty >= self.height:
                continue
            src_row = other.grid[sy]
            dst_row = self.grid[ty]
            for sx in range(other.width):
                color = src_row[sx]
                if color is None:
                    continue
                tx = int(ox) + sx
                if 0 <= tx < self.width:
                    dst_row[tx] = color

    def flip_x(self) -> PixelCanvas:
        """Return a horizontally mirrored copy of this canvas."""
        out = PixelCanvas(self.width, self.height)
        for y in range(self.height):
            out.grid[y] = list(reversed(self.grid[y]))
        return out

    def apply_outline(self, outline_color: str) -> PixelCanvas:
        """Apply exact 4-connected 1px outline around opaque pixels."""
        out = PixelCanvas(self.width, self.height)
        w, h = self.width, self.height
        grid = self.grid
        for y in range(h):
            for x in range(w):
                if grid[y][x] is not None:
                    out.grid[y][x] = grid[y][x]
                else:
                    if (
                        (x > 0 and grid[y][x - 1] is not None)
                        or (x + 1 < w and grid[y][x + 1] is not None)
                        or (y > 0 and grid[y - 1][x] is not None)
                        or (y + 1 < h and grid[y + 1][x] is not None)
                    ):
                        out.grid[y][x] = outline_color
        return out

    def draw_text(
        self,
        text: str,
        x: int,
        y: int,
        color: str,
        scale: int = 1,
        letter_spacing: int = 1,
        compact: bool = False,
        shadow_color: str | None = None,
    ) -> int:
        """Draw crisp bitmap text. Returns total rendered width."""
        font = PIXEL_FONT_3X5 if compact else PIXEL_FONT_5X7
        glyph_w = 3 if compact else 5
        cursor_x = int(x)
        upper = text.upper()
        for ch in upper:
            glyph = font.get(ch, font.get("?"))
            if glyph:
                for gy, row_bits in enumerate(glyph):
                    for gx, bit in enumerate(row_bits):
                        if bit == "1":
                            if shadow_color:
                                self.rect(
                                    cursor_x + gx * scale,
                                    int(y) + gy * scale + 1,
                                    scale,
                                    scale,
                                    shadow_color,
                                )
                            self.rect(
                                cursor_x + gx * scale,
                                int(y) + gy * scale,
                                scale,
                                scale,
                                color,
                            )
            cursor_x += (glyph_w + letter_spacing) * scale
        return cursor_x - int(x) - (letter_spacing * scale if upper else 0)

    def draw_text_centered(
        self,
        text: str,
        y: int,
        color: str,
        scale: int = 1,
        letter_spacing: int = 1,
        compact: bool = False,
        shadow_color: str | None = None,
        area_x: int = 0,
        area_w: int | None = None,
    ) -> None:
        w = self.width if area_w is None else area_w
        tw = measure_text(text, scale=scale, letter_spacing=letter_spacing, compact=compact)
        tx = int(area_x + (w - tw) // 2)
        self.draw_text(
            text,
            tx,
            y,
            color,
            scale=scale,
            letter_spacing=letter_spacing,
            compact=compact,
            shadow_color=shadow_color,
        )

    def draw_hud_frame(
        self,
        x: int,
        y: int,
        w: int,
        h: int,
        bg: str,
        border: str,
        corner: str,
        inner: str | None = None,
    ) -> None:
        """Draw a stepped 16-bit RPG window frame with corner brackets."""
        # Fill interior clipped by 1px corners
        self.rect(x + 1, y, w - 2, h, bg)
        self.rect(x, y + 1, w, h - 2, bg)

        # Outer border edges
        self.rect(x + 2, y, w - 4, 1, border)
        self.rect(x + 2, y + h - 1, w - 4, 1, border)
        self.rect(x, y + 2, 1, h - 4, border)
        self.rect(x + w - 1, y + 2, 1, h - 4, border)

        # Optional recessed inner bevel line
        if inner:
            self.rect(x + 2, y + 2, w - 4, 1, inner)
            self.rect(x + 2, y + h - 3, w - 4, 1, inner)
            self.rect(x + 2, y + 2, 1, h - 4, inner)
            self.rect(x + w - 3, y + 2, 1, h - 4, inner)

        # Stepped corner highlights
        corners = [
            (x + 1, y + 1),
            (x + w - 2, y + 1),
            (x + 1, y + h - 2),
            (x + w - 2, y + h - 2),
            # Outer corner ticks
            (x, y + 2),
            (x + 2, y),
            (x + w - 1, y + 2),
            (x + w - 3, y),
            (x, y + h - 3),
            (x + 2, y + h - 1),
            (x + w - 1, y + h - 3),
            (x + w - 3, y + h - 1),
        ]
        for cx, cy in corners:
            self.px(cx, cy, corner)

    def draw_panel(
        self,
        x: int,
        y: int,
        w: int,
        h: int,
        bg: str,
        border: str,
        accent_corner: str | None = None,
        top_strip: str | None = None,
    ) -> None:
        """Draw a sleek modern 16-bit card panel with thin 1px bevel and corner ticks."""
        # Rounded 1px clipped corners
        self.rect(x + 1, y, w - 2, h, border)
        self.rect(x, y + 1, w, h - 2, border)
        self.rect(x + 1, y + 1, w - 2, h - 2, bg)
        if top_strip:
            self.rect(x + 2, y + 1, w - 4, 1, top_strip)
        if accent_corner:
            # Crisp 3px L-bracket ticks inside each corner
            self.rect(x + 1, y + 1, 3, 1, accent_corner)
            self.rect(x + 1, y + 1, 1, 3, accent_corner)
            self.rect(x + w - 4, y + 1, 3, 1, accent_corner)
            self.rect(x + w - 2, y + 1, 1, 3, accent_corner)
            self.rect(x + 1, y + h - 2, 3, 1, accent_corner)
            self.rect(x + 1, y + h - 4, 1, 3, accent_corner)
            self.rect(x + w - 4, y + h - 2, 3, 1, accent_corner)
            self.rect(x + w - 2, y + h - 4, 1, 3, accent_corner)

    def bayer_gradient_rect(
        self,
        x: int,
        y: int,
        w: int,
        h: int,
        colors: Sequence[str],
    ) -> None:
        """Fill rectangle with crisp horizontal 16-bit bands and narrow Bayer dither seams."""
        if not colors:
            return
        if len(colors) == 1 or h <= len(colors):
            self.rect(x, y, w, h, colors[0])
            return
        # Clean solid bands with 2-row checkerboard dither transitions keep SVGs tiny & authentic
        n = len(colors)
        band_h = max(2, h // n)
        for i, col in enumerate(colors):
            by = int(y) + i * band_h
            bh = (int(y) + int(h) - by) if i == n - 1 else band_h
            if bh <= 0:
                continue
            self.rect(x, by, w, bh, col)
            if i < n - 1 and bh >= 3:
                next_col = colors[i + 1]
                seam_y = by + bh - 2
                for dx in range(int(w)):
                    if dx % 2 == 0:
                        self.px(int(x) + dx, seam_y, next_col)
                    if dx % 2 == 1:
                        self.px(int(x) + dx, seam_y + 1, col)

    def glow_oval(
        self,
        cx: float,
        cy: float,
        rx: float,
        ry: float,
        color: str,
        density: float = 0.35,
    ) -> None:
        """Draw a subtle ordered-dither light pool (16-bit screen/lamp glow)."""
        bayer4 = (
            (0, 8, 2, 10),
            (12, 4, 14, 6),
            (3, 11, 1, 9),
            (15, 7, 13, 5),
        )
        for py in range(int(cy - ry), int(cy + ry) + 1):
            for px in range(int(cx - rx), int(cx + rx) + 1):
                nx = (px - cx) / max(0.01, rx)
                ny = (py - cy) / max(0.01, ry)
                d2 = nx * nx + ny * ny
                if d2 <= 1.0:
                    falloff = (1.0 - d2) * density
                    threshold = (bayer4[py & 3][px & 3] + 0.5) / 16.0
                    if falloff > threshold:
                        self.px(px, py, color)

    def rle_rects(self, indent: str = "  ") -> list[str]:
        """Serialize pixel grid into compact 2D-merged SVG rects grouped by fill color."""
        w, h = self.width, self.height
        grid = self.grid
        visited = [[False] * w for _ in range(h)]
        by_color: dict[str, list[tuple[int, int, int, int]]] = {}

        for y in range(h):
            row = grid[y]
            vis_row = visited[y]
            for x in range(w):
                if vis_row[x]:
                    continue
                color = row[x]
                if color is None:
                    vis_row[x] = True
                    continue
                # Expand horizontal run
                rw = 1
                while x + rw < w and not vis_row[x + rw] and row[x + rw] == color:
                    rw += 1
                # Expand vertical height while entire horizontal span matches
                rh = 1
                while y + rh < h:
                    next_row = grid[y + rh]
                    next_vis = visited[y + rh]
                    if all(
                        not next_vis[x + dx] and next_row[x + dx] == color
                        for dx in range(rw)
                    ):
                        rh += 1
                    else:
                        break
                for dy in range(rh):
                    next_vis = visited[y + dy]
                    for dx in range(rw):
                        next_vis[x + dx] = True
                by_color.setdefault(color, []).append((x, y, rw, rh))

        out: list[str] = []
        for color, rects in by_color.items():
            out.append(f'{indent}<g fill="{color}">')
            for rx, ry, rw, rh in rects:
                out.append(f'{indent}  <rect x="{rx}" y="{ry}" width="{rw}" height="{rh}"/>')
            out.append(f"{indent}</g>")
        return out

    def to_svg(
        self,
        scale: int = 1,
        title: str | None = None,
        desc: str | None = None,
    ) -> str:
        """Render canvas as standalone crisp-edge SVG document."""
        out_w = self.width * scale
        out_h = self.height * scale
        aria = escape(title or "NOXSANS pixel art")
        lines = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{out_w}" height="{out_h}" '
            f'viewBox="0 0 {self.width} {self.height}" shape-rendering="crispEdges" '
            f'role="img" aria-label="{aria}">'
        ]
        if title:
            lines.append(f"  <title>{escape(title)}</title>")
        if desc:
            lines.append(f"  <desc>{escape(desc)}</desc>")
        lines.extend(self.rle_rects(indent="  "))
        lines.append("</svg>")
        return "\n".join(lines) + "\n"

    def save_svg(
        self,
        path: str | Path,
        scale: int = 1,
        title: str | None = None,
        desc: str | None = None,
    ) -> Path:
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(self.to_svg(scale=scale, title=title, desc=desc), encoding="utf-8")
        return target


def save_animated_svg(
    frames: Sequence[PixelCanvas],
    path: str | Path,
    frame_durations_ms: Iterable[int] | int = 700,
    scale: int = 1,
    title: str | None = None,
    desc: str | None = None,
) -> Path:
    """Save sequence of same-sized PixelCanvas frames as CSS-animated crisp SVG."""
    if not frames:
        raise ValueError("frames must not be empty")
    width, height = frames[0].width, frames[0].height
    if isinstance(frame_durations_ms, int):
        durations = [frame_durations_ms] * len(frames)
    else:
        durations = list(frame_durations_ms)
    if len(durations) != len(frames):
        raise ValueError("frame_durations_ms length must match frames length")

    total_ms = sum(durations)
    total_s = total_ms / 1000.0
    out_w = width * scale
    out_h = height * scale
    aria = escape(title or "NOXSANS animated pixel sprite")

    css_lines: list[str] = [
        "    .frame { opacity: 0; animation-timing-function: steps(1, end); animation-iteration-count: infinite; }"
    ]
    elapsed = 0
    for idx, dur in enumerate(durations):
        start_pct = (elapsed / total_ms) * 100.0
        end_pct = ((elapsed + dur) / total_ms) * 100.0
        elapsed += dur
        anim_name = f"pf{idx}"
        css_lines.append(
            f"    .f{idx} {{ animation: {anim_name} {total_s:.3f}s steps(1, end) infinite; }}"
        )
        if idx == 0:
            css_lines.append(
                f"    @keyframes {anim_name} {{ 0% {{ opacity: 1; }} {end_pct:.3f}% {{ opacity: 0; }} 100% {{ opacity: 0; }} }}"
            )
        elif end_pct >= 99.999:
            css_lines.append(
                f"    @keyframes {anim_name} {{ 0% {{ opacity: 0; }} {start_pct:.3f}% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}"
            )
        else:
            css_lines.append(
                f"    @keyframes {anim_name} {{ 0% {{ opacity: 0; }} {start_pct:.3f}% {{ opacity: 1; }} {end_pct:.3f}% {{ opacity: 0; }} 100% {{ opacity: 0; }} }}"
            )

    css_lines.append("    @media (prefers-reduced-motion: reduce) {")
    css_lines.append("      .frame { animation: none; opacity: 0; }")
    css_lines.append("      .f0 { opacity: 1; }")
    css_lines.append("    }")

    lines: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{out_w}" height="{out_h}" '
        f'viewBox="0 0 {width} {height}" shape-rendering="crispEdges" '
        f'role="img" aria-label="{aria}">',
    ]
    if title:
        lines.append(f"  <title>{escape(title)}</title>")
    if desc:
        lines.append(f"  <desc>{escape(desc)}</desc>")
    lines.append("  <style>")
    lines.extend(css_lines)
    lines.append("  </style>")

    # Emit shared static pixels once as base layer; emit only delta pixels per animated frame
    base = PixelCanvas(width, height)
    diff_frames: list[PixelCanvas] = [PixelCanvas(width, height) for _ in frames]
    for y in range(height):
        for x in range(width):
            vals = [f.grid[y][x] for f in frames]
            first = vals[0]
            if all(v == first for v in vals):
                base.grid[y][x] = first
            else:
                for i, v in enumerate(vals):
                    diff_frames[i].grid[y][x] = v

    lines.append('  <g class="static-base">')
    lines.extend(base.rle_rects(indent="    "))
    lines.append("  </g>")

    for idx, frame in enumerate(diff_frames):
        lines.append(f'  <g class="frame f{idx}">')
        lines.extend(frame.rle_rects(indent="    "))
        lines.append("  </g>")

    lines.append("</svg>")
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return target
