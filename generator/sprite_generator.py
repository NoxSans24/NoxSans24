"""Python port of the 48x48 pixel character renderer from pixel_character_generator.html."""

from __future__ import annotations

from copy import deepcopy
from pathlib import Path
from typing import Any

from .palette import (
    ASH_MID,
    CHARCOAL,
    FROST,
    GRAPHITE,
    INK_DEEP,
    MID_GRAY,
    OBSIDIAN,
    PEWTER,
    SILVER,
    STEEL_DARK,
    WHITE,
    derive_shades,
    get_outline_color,
    shift_color,
)
from .pixel_engine import PixelCanvas, save_animated_svg

GRID = 48

POSES: list[tuple[str, str]] = [
    ("seated", "SEATED"),
    ("standing", "STANDING"),
    ("waving", "WAVING"),
    ("thinking", "THINKING"),
    ("peace", "PEACE"),
    ("crossed", "CROSSED"),
    ("walking", "WALKING"),
    ("laptop", "LAPTOP"),
]

EXPRESSIONS: list[tuple[str, str]] = [
    ("calm", "CALM"),
    ("smile", "SMILE"),
    ("laugh", "LAUGH"),
    ("serious", "SERIOUS"),
    ("surprised", "SHOCKED"),
    ("wink", "WINK"),
    ("sleepy", "SLEEPY"),
    ("confused", "CONFUSED"),
    ("confident", "PROUD"),
]

NOXSANS_DEFAULT_CFG: dict[str, Any] = {
    "pose": "seated",
    "expression": "calm",
    "hairStyle": "parted",
    "glassesStyle": "octagonal",
    "outfitStyle": "shirt-rolled",
    "undershirt": True,
    "watch": True,
    "stool": True,
    "monochromeMode": True,
    "colors": {
        "skin": FROST,
        "hair": CHARCOAL,
        "shirt": SILVER,
        "pants": GRAPHITE,
        "glasses": WHITE,
    },
    "bgMode": "solid",
    "bgColor": OBSIDIAN,
    "outline": "black",
    "flip": False,
    "showEffects": True,
}


def render_character_sprite(
    cfg: dict[str, Any] | None = None,
    *,
    bob_y: int = 0,
    blink: bool = False,
    pose: str | None = None,
    expression: str | None = None,
    show_bg: bool = True,
) -> PixelCanvas:
    """Render a 48x48 PixelCanvas faithfully matching the HTML character generator."""
    c = deepcopy(NOXSANS_DEFAULT_CFG)
    if cfg:
        for k, v in cfg.items():
            if k == "colors" and isinstance(v, dict):
                c["colors"].update(v)
            else:
                c[k] = v

    active_pose = pose or c["pose"]
    active_expr = expression or c["expression"]
    mono = bool(c.get("monochromeMode", True))

    skin = derive_shades(c["colors"]["skin"])
    hair = derive_shades(c["colors"]["hair"])
    shirt = derive_shades(c["colors"]["shirt"])
    pants = derive_shades(c["colors"]["pants"])
    glasses = derive_shades(c["colors"]["glasses"])

    if mono:
        watch_color = CHARCOAL
        watch_hi = PEWTER
        stool_top = STEEL_DARK
        stool_leg = GRAPHITE
        white_shirt = WHITE
        sock_dark = GRAPHITE
        shoe_dark = INK_DEEP
        button_color = MID_GRAY
        laptop_body = STEEL_DARK
        laptop_screen = CHARCOAL
        laptop_logo = WHITE
        laptop_base = MID_GRAY
        blush_color = SILVER
        mouth_dark = GRAPHITE
        mouth_teeth = WHITE
        eye_ink = OBSIDIAN
        fx_primary = WHITE
        fx_secondary = SILVER
        shadow_color = GRAPHITE
    else:
        watch_color = "#202328"
        watch_hi = "#4B5563"
        stool_top = "#4E392C"
        stool_leg = "#38281E"
        white_shirt = "#F4F4F5"
        sock_dark = "#27272A"
        shoe_dark = "#18181B"
        button_color = "#5B7A96"
        laptop_body = "#374151"
        laptop_screen = "#1F2937"
        laptop_logo = "#60A5FA"
        laptop_base = "#4B5563"
        blush_color = "#E5989B"
        mouth_dark = "#7F1D1D"
        mouth_teeth = "#FFFFFF"
        eye_ink = "#18181B"
        fx_primary = "#5B8DB8"
        fx_secondary = "#71717A"
        shadow_color = "#D4D1C7"

    brow_color = shift_color(c["colors"]["hair"], -8)

    final_canvas = PixelCanvas(
        GRID,
        GRID,
        bg=c["bgColor"] if (show_bg and c["bgMode"] == "solid") else None,
    )

    # Ground shadow and optional stool (kept outside character outline pass)
    bg_sprite = PixelCanvas(GRID, GRID)
    if active_pose == "seated":
        bg_sprite.oval(24, 44, 12, 2, shadow_color)
        if c["stool"]:
            bg_sprite.rect(14, 38, 17, 3, stool_top)
            bg_sprite.rect(14, 38, 17, 1, shift_color(stool_top, 18))
            bg_sprite.rect(15, 41, 2, 4, stool_leg)
            bg_sprite.rect(28, 41, 2, 4, stool_leg)
            bg_sprite.rect(16, 42, 13, 1, stool_leg)
    else:
        bg_sprite.oval(24, 44, 9, 2, shadow_color)

    buf = PixelCanvas(GRID, GRID)
    hy = 6 + bob_y
    ty = 21 + bob_y
    lean = 1 if active_pose == "walking" else 0

    # Back hair & ears
    if c["hairStyle"] != "buzz":
        buf.rect(16, hy + 2, 16, 12, hair["deep"])
        buf.rect(15, hy + 5, 2, 7, hair["deep"])
        buf.rect(31, hy + 5, 2, 7, hair["deep"])

    buf.rect(15, hy + 8, 2, 4, skin["shadow"])
    buf.px(16, hy + 9, skin["base"])
    buf.rect(31, hy + 8, 2, 4, skin["shadow"])
    buf.px(31, hy + 9, skin["base"])

    # Legs & trousers
    if active_pose == "seated":
        buf.rect(16, 33 + bob_y, 16, 6, pants["base"])
        buf.rect(16, 37 + bob_y, 15, 2, pants["shadow"])
        buf.rect(18, 32 + bob_y, 12, 5, pants["base"])
        buf.rect(17, 33 + bob_y, 2, 5, pants["shadow"])
        buf.rect(19, 32 + bob_y, 9, 1, pants["light"])
        buf.rect(25, 34 + bob_y, 9, 5, pants["base"])
        buf.rect(27, 37 + bob_y, 9, 4, pants["shadow"])
        buf.rect(34, 38 + bob_y, 3, 4, sock_dark)
        buf.rect(17, 38 + bob_y, 5, 5, pants["deep"])
        buf.rect(17, 42 + bob_y, 5, 2, shoe_dark)
    elif active_pose == "walking":
        buf.rect(17, 34, 5, 8, pants["shadow"])
        buf.rect(15, 41, 6, 3, shoe_dark)
        buf.rect(25, 34, 6, 7, pants["base"])
        buf.rect(27, 40, 6, 3, shoe_dark)
        buf.rect(24, 34, 2, 4, pants["light"])
    else:
        buf.rect(18, 34, 5, 8, pants["base"])
        buf.rect(22, 34, 1, 8, pants["shadow"])
        buf.rect(25, 34, 5, 8, pants["base"])
        buf.rect(29, 34, 1, 8, pants["shadow"])
        buf.rect(17, 42, 6, 2, shoe_dark)
        buf.rect(25, 42, 6, 2, shoe_dark)
        buf.px(18, 42, sock_dark)
        buf.px(26, 42, sock_dark)

    # Torso & shirt details
    tx = 16 + lean
    buf.rect(tx, ty, 16, 13, shirt["base"])
    buf.rect(tx, ty, 1, 13, shirt["light"])
    buf.rect(tx + 15, ty, 1, 13, shirt["shadow"])
    buf.rect(tx, ty + 11, 16, 2, shirt["shadow"])
    buf.rect(tx + 3, ty + 6, 1, 4, shirt["light"])
    buf.rect(tx + 11, ty + 5, 1, 5, shirt["shadow"])

    if c["outfitStyle"] in ("shirt-rolled", "shirt-neat"):
        buf.rect(tx + 3, ty - 1, 4, 3, shirt["light"])
        buf.rect(tx + 9, ty - 1, 4, 3, shirt["light"])
        buf.px(tx + 4, ty + 1, shirt["shadow"])
        buf.px(tx + 11, ty + 1, shirt["shadow"])
        if c["undershirt"]:
            buf.rect(tx + 6, ty - 1, 4, 2, white_shirt)
            buf.rect(tx + 7, ty + 1, 2, 1, white_shirt)
        else:
            buf.rect(tx + 6, ty - 1, 4, 2, skin["shadow"])
        buf.rect(tx + 7, ty + 2, 2, 11, shirt["light"])
        buf.px(tx + 8, ty + 4, button_color)
        buf.px(tx + 8, ty + 7, button_color)
        buf.px(tx + 8, ty + 10, button_color)
    elif c["outfitStyle"] == "hoodie":
        buf.rect(tx + 3, ty - 1, 10, 3, shirt["shadow"])
        buf.rect(tx + 5, ty, 6, 2, shirt["deep"])
        buf.rect(tx + 5, ty + 2, 1, 5, white_shirt)
        buf.rect(tx + 10, ty + 2, 1, 5, white_shirt)
        buf.rect(tx + 3, ty + 8, 10, 4, shirt["shadow"])
        buf.rect(tx + 4, ty + 9, 8, 2, shirt["base"])
    else:
        buf.rect(tx + 5, ty - 1, 6, 2, shirt["shadow"])
        if c["undershirt"]:
            buf.rect(tx + 6, ty, 4, 1, white_shirt)

    # Neck & head
    buf.rect(21 + lean, hy + 12, 6, 4, skin["shadow"])
    buf.rect(22 + lean, hy + 13, 4, 2, skin["base"])
    buf.rect(17, hy + 3, 14, 11, skin["base"])
    buf.rect(18, hy + 14, 12, 1, skin["base"])
    buf.rect(19, hy + 15, 10, 1, skin["shadow"])
    buf.rect(17, hy + 11, 2, 3, skin["shadow"])
    buf.rect(29, hy + 11, 2, 3, skin["shadow"])
    buf.rect(20, hy + 14, 8, 1, skin["shadow"])

    # Arms, hands, and watch
    sleeve_len = 5 if c["outfitStyle"] in ("shirt-rolled", "tshirt") else 9
    if active_pose == "seated":
        buf.rect(12, ty + 1, 4, sleeve_len, shirt["base"])
        buf.rect(12, ty + sleeve_len, 4, 1, shirt["light"])
        buf.rect(32, ty + 1, 4, sleeve_len, shirt["base"])
        buf.rect(32, ty + sleeve_len, 4, 1, shirt["shadow"])
        buf.rect(12, ty + sleeve_len + 1, 4, 4, skin["base"])
        buf.rect(13, ty + sleeve_len + 5, 4, 3, skin["shadow"])
        buf.rect(32, ty + sleeve_len + 1, 4, 4, skin["base"])
        buf.rect(31, ty + sleeve_len + 5, 4, 3, skin["shadow"])
        if c["watch"]:
            buf.rect(32, ty + sleeve_len + 3, 4, 2, watch_color)
            buf.px(33, ty + sleeve_len + 3, watch_hi)
    elif active_pose == "standing":
        buf.rect(12, ty + 1, 4, sleeve_len, shirt["base"])
        buf.rect(12, ty + sleeve_len, 4, 1, shirt["light"])
        buf.rect(32, ty + 1, 4, sleeve_len, shirt["base"])
        buf.rect(32, ty + sleeve_len, 4, 1, shirt["shadow"])
        buf.rect(12, ty + sleeve_len + 1, 4, 12 - sleeve_len, skin["base"])
        buf.rect(32, ty + sleeve_len + 1, 4, 12 - sleeve_len, skin["base"])
        if c["watch"]:
            buf.rect(32, ty + 10, 4, 2, watch_color)
            buf.px(33, ty + 10, watch_hi)
    elif active_pose == "waving":
        buf.rect(10, ty - 2, 5, 5, shirt["base"])
        buf.rect(8, ty - 7, 4, 6, skin["base"])
        buf.rect(7, ty - 9, 5, 3, skin["light"])
        buf.rect(32, ty + 1, 4, sleeve_len, shirt["base"])
        buf.rect(32, ty + sleeve_len + 1, 4, 12 - sleeve_len, skin["base"])
        if c["watch"]:
            buf.rect(32, ty + 10, 4, 2, watch_color)
            buf.px(33, ty + 10, watch_hi)
    elif active_pose == "thinking":
        buf.rect(12, ty + 1, 4, 6, shirt["base"])
        buf.rect(12, ty + 7, 10, 3, skin["base"])
        buf.rect(32, ty + 1, 4, 6, shirt["base"])
        buf.rect(28, ty - 3, 4, 7, skin["base"])
        buf.rect(25, ty - 4, 4, 3, skin["light"])
        if c["watch"]:
            buf.rect(29, ty + 1, 3, 2, watch_color)
    elif active_pose == "peace":
        buf.rect(12, ty + 1, 4, sleeve_len, shirt["base"])
        buf.rect(12, ty + sleeve_len + 1, 4, 12 - sleeve_len, skin["base"])
        buf.rect(32, ty + 1, 4, 5, shirt["base"])
        buf.rect(33, ty - 4, 3, 6, skin["base"])
        buf.rect(32, ty - 6, 4, 3, skin["light"])
        buf.px(32, ty - 8, skin["light"])
        buf.px(35, ty - 8, skin["light"])
        if c["watch"]:
            buf.rect(33, ty - 1, 3, 2, watch_color)
    elif active_pose == "crossed":
        buf.rect(12, ty + 1, 4, 5, shirt["base"])
        buf.rect(32, ty + 1, 4, 5, shirt["base"])
        buf.rect(13, ty + 4, 22, 4, shirt["light"])
        buf.rect(15, ty + 6, 18, 2, skin["base"])
        buf.rect(14, ty + 5, 4, 3, skin["shadow"])
        if c["watch"]:
            buf.rect(26, ty + 5, 3, 3, watch_color)
            buf.px(27, ty + 5, watch_hi)
    elif active_pose == "walking":
        buf.rect(12, ty + 2, 4, 5, shirt["base"])
        buf.rect(11, ty + 7, 4, 6, skin["base"])
        buf.rect(33, ty, 4, 5, shirt["base"])
        buf.rect(34, ty + 5, 4, 6, skin["base"])
        if c["watch"]:
            buf.rect(34, ty + 8, 4, 2, watch_color)
    elif active_pose == "laptop":
        buf.rect(12, ty + 1, 4, 6, shirt["base"])
        buf.rect(32, ty + 1, 4, 6, shirt["base"])
        buf.rect(15, ty + 3, 18, 8, laptop_body)
        buf.rect(16, ty + 4, 16, 6, laptop_screen)
        buf.rect(23, ty + 6, 2, 2, laptop_logo)
        buf.rect(13, ty + 11, 22, 2, laptop_base)
        buf.rect(13, ty + 8, 3, 3, skin["base"])
        buf.rect(32, ty + 8, 3, 3, skin["base"])
        if c["watch"]:
            buf.rect(32, ty + 9, 3, 2, watch_color)

    # Expression layer
    ey = hy + 9
    buf.px(23, hy + 11, skin["shadow"])
    buf.px(24, hy + 11, skin["light"])

    def draw_brows(l_off: int = 0, r_off: int = 0) -> None:
        buf.rect(19, ey - 3 + l_off, 4, 1, brow_color)
        buf.rect(25, ey - 3 + r_off, 4, 1, brow_color)

    def draw_eye(x: int, style: str) -> None:
        if style == "closed" or blink:
            buf.rect(x, ey, 3, 1, eye_ink)
        elif style == "arc":
            buf.px(x, ey + 1, eye_ink)
            buf.px(x + 1, ey, eye_ink)
            buf.px(x + 2, ey + 1, eye_ink)
        elif style == "wide":
            buf.rect(x, ey - 1, 3, 3, mouth_teeth)
            buf.rect(x + 1, ey - 1, 1, 3, eye_ink)
            buf.px(x + 1, ey - 1, mouth_teeth)
        elif style == "half":
            buf.rect(x, ey, 3, 1, eye_ink)
            buf.rect(x + 1, ey + 1, 1, 1, eye_ink)
        else:
            buf.rect(x, ey - 1, 3, 2, eye_ink)
            buf.px(x, ey - 1, mouth_teeth)

    mouth_y = hy + 13
    if active_expr == "calm":
        draw_brows(0, 0)
        draw_eye(20, "open")
        draw_eye(25, "open")
        buf.rect(22, mouth_y, 4, 1, skin["deep"])
    elif active_expr == "smile":
        draw_brows(0, 0)
        draw_eye(20, "open")
        draw_eye(25, "open")
        buf.px(21, mouth_y - 1, skin["deep"])
        buf.rect(22, mouth_y, 4, 1, skin["deep"])
        buf.px(26, mouth_y - 1, skin["deep"])
        buf.px(19, ey + 2, blush_color)
        buf.px(28, ey + 2, blush_color)
    elif active_expr == "laugh":
        draw_brows(-1, -1)
        draw_eye(20, "arc")
        draw_eye(25, "arc")
        buf.rect(22, mouth_y - 1, 4, 2, mouth_dark)
        buf.rect(22, mouth_y - 1, 4, 1, mouth_teeth)
        buf.px(19, ey + 2, blush_color)
        buf.px(28, ey + 2, blush_color)
    elif active_expr == "serious":
        draw_brows(1, 1)
        draw_eye(20, "half")
        draw_eye(25, "half")
        buf.rect(22, mouth_y, 4, 1, GRAPHITE)
    elif active_expr == "surprised":
        draw_brows(-1, -1)
        draw_eye(20, "wide")
        draw_eye(25, "wide")
        buf.rect(23, mouth_y - 1, 2, 2, mouth_dark)
    elif active_expr == "wink":
        draw_brows(0, -1)
        draw_eye(20, "open")
        draw_eye(25, "closed")
        buf.rect(22, mouth_y, 3, 1, skin["deep"])
        buf.px(25, mouth_y - 1, skin["deep"])
    elif active_expr == "sleepy":
        draw_brows(1, 1)
        draw_eye(20, "half")
        draw_eye(25, "half")
        buf.rect(23, mouth_y, 2, 1, skin["deep"])
    elif active_expr == "confused":
        draw_brows(-1, 1)
        draw_eye(20, "open")
        draw_eye(25, "open")
        buf.px(22, mouth_y, skin["deep"])
        buf.px(23, mouth_y - 1, skin["deep"])
        buf.px(24, mouth_y, skin["deep"])
        buf.px(25, mouth_y - 1, skin["deep"])
    elif active_expr == "confident":
        draw_brows(0, -1)
        draw_eye(20, "half")
        draw_eye(25, "half")
        buf.rect(22, mouth_y, 3, 1, skin["deep"])
        buf.px(25, mouth_y - 1, skin["deep"])

    # Glasses
    if c["glassesStyle"] != "none":
        g_col = glasses["base"]
        g_hi = glasses["light"]
        if c["glassesStyle"] in ("octagonal", "round"):
            buf.rect(19, ey - 2, 4, 1, g_col)
            buf.rect(19, ey + 2, 4, 1, g_col)
            buf.rect(18, ey - 1, 1, 3, g_col)
            buf.rect(23, ey - 1, 1, 3, g_col)
            buf.rect(25, ey - 2, 4, 1, g_col)
            buf.rect(25, ey + 2, 4, 1, g_col)
            buf.rect(24, ey - 1, 1, 3, g_col)
            buf.rect(29, ey - 1, 1, 3, g_col)
            buf.px(24, ey - 1, g_col)
            buf.px(17, ey - 1, g_col)
            buf.px(30, ey - 1, g_col)
            buf.px(19, ey - 1, g_hi)
            buf.px(25, ey - 1, g_hi)
        elif c["glassesStyle"] == "square":
            buf.rect(18, ey - 2, 6, 1, g_col)
            buf.rect(18, ey + 2, 6, 1, g_col)
            buf.rect(18, ey - 2, 1, 5, g_col)
            buf.rect(23, ey - 2, 1, 5, g_col)
            buf.rect(24, ey - 2, 6, 1, g_col)
            buf.rect(24, ey + 2, 6, 1, g_col)
            buf.rect(24, ey - 2, 1, 5, g_col)
            buf.rect(29, ey - 2, 1, 5, g_col)

    # Front hair & bangs
    if c["hairStyle"] == "parted":
        buf.rect(16, hy, 16, 4, hair["base"])
        buf.rect(18, hy - 1, 12, 2, hair["base"])
        buf.rect(16, hy + 3, 4, 4, hair["base"])
        buf.rect(28, hy + 3, 4, 4, hair["base"])
        buf.rect(19, hy + 3, 3, 3, hair["base"])
        buf.rect(25, hy + 3, 3, 3, hair["base"])
        buf.px(22, hy + 4, hair["shadow"])
        buf.px(24, hy + 4, hair["shadow"])
        buf.rect(19, hy + 1, 3, 1, hair["light"])
        buf.rect(25, hy + 1, 3, 1, hair["light"])
    elif c["hairStyle"] == "side":
        buf.rect(16, hy, 16, 4, hair["base"])
        buf.rect(18, hy - 1, 12, 1, hair["base"])
        buf.rect(16, hy + 3, 10, 3, hair["base"])
        buf.rect(27, hy + 3, 5, 2, hair["shadow"])
        buf.rect(19, hy + 1, 5, 1, hair["light"])
    elif c["hairStyle"] == "short":
        buf.rect(17, hy, 14, 4, hair["base"])
        buf.rect(16, hy + 2, 16, 2, hair["base"])
        buf.rect(20, hy + 1, 4, 1, hair["light"])
    elif c["hairStyle"] == "curly":
        buf.oval(24, hy + 2, 9, 4, hair["base"])
        buf.oval(17, hy + 4, 2, 3, hair["shadow"])
        buf.oval(31, hy + 4, 2, 3, hair["shadow"])
        buf.px(20, hy, hair["light"])
        buf.px(25, hy - 1, hair["light"])
        buf.px(28, hy + 1, hair["light"])
    elif c["hairStyle"] == "buzz":
        buf.rect(17, hy + 2, 14, 3, hair["shadow"])
        buf.rect(18, hy + 1, 12, 1, hair["shadow"])

    # Soft dark outline pass on monochrome canvas uses graphite/mid-gray contrast on obsidian
    outlined = buf
    if c["outline"] != "none":
        outline_col = MID_GRAY if (mono and show_bg and c["bgColor"] == OBSIDIAN) else get_outline_color(c["outline"])
        outlined = buf.apply_outline(outline_col)

    layer = PixelCanvas(GRID, GRID)
    layer.blit(bg_sprite, 0, 0)
    layer.blit(outlined, 0, 0)
    if c["flip"]:
        layer = layer.flip_x()

    final_canvas.blit(layer, 0, 0)

    # Expression / pose pixel effects (kept unflipped for readable glyphs)
    if c["showEffects"]:
        if active_pose == "waving":
            final_canvas.rect(41 if c["flip"] else 4, hy + 8, 1, 3, fx_primary)
            final_canvas.rect(43 if c["flip"] else 2, hy + 9, 1, 2, fx_secondary)
        if active_expr == "confused":
            final_canvas.rect(35, hy + 1, 3, 1, fx_primary)
            final_canvas.rect(37, hy + 2, 1, 2, fx_primary)
            final_canvas.rect(36, hy + 3, 1, 2, fx_primary)
            final_canvas.px(36, hy + 6, fx_primary)
        elif active_expr == "sleepy":
            final_canvas.rect(34, hy + 2, 3, 1, fx_secondary)
            final_canvas.px(35, hy + 3, fx_secondary)
            final_canvas.rect(34, hy + 4, 3, 1, fx_secondary)
            final_canvas.rect(38, hy - 1, 2, 1, fx_secondary)
            final_canvas.rect(38, hy, 2, 1, fx_secondary)
        elif active_expr == "surprised":
            final_canvas.rect(35, hy + 1, 1, 4, fx_primary)
            final_canvas.px(35, hy + 6, fx_primary)
        elif active_expr == "laugh":
            final_canvas.rect(36, hy + 2, 1, 3, fx_primary)
            final_canvas.rect(35, hy + 3, 3, 1, fx_primary)

    return final_canvas


def generate_avatar_svg(out_path: str | Path, scale: int = 4) -> Path:
    """Generate static 48x48 RPG-framed NoxSans avatar SVG."""
    canvas = PixelCanvas(56, 56, bg=OBSIDIAN)
    canvas.draw_hud_frame(0, 0, 56, 56, bg=CHARCOAL, border=MID_GRAY, corner=WHITE, inner=GRAPHITE)
    sprite = render_character_sprite(
        NOXSANS_DEFAULT_CFG,
        pose="seated",
        expression="calm",
        show_bg=False,
    )
    canvas.blit(sprite, 4, 4)
    return canvas.save_svg(
        out_path,
        scale=scale,
        title="NoxSans Pixel Character Avatar",
        desc="Code-generated monochrome 16-bit pixel avatar of Muhammad Ihsan Hanafi (NoxSans).",
    )


def generate_idle_svg(out_path: str | Path, scale: int = 4) -> Path:
    """Generate animated breathing + blinking NoxSans idle sprite SVG."""
    frames: list[PixelCanvas] = []
    sequence = [
        (0, False),
        (1, False),
        (0, False),
        (0, True),
    ]
    for bob_y, blink in sequence:
        canvas = PixelCanvas(56, 56, bg=OBSIDIAN)
        canvas.draw_hud_frame(0, 0, 56, 56, bg=CHARCOAL, border=MID_GRAY, corner=WHITE, inner=GRAPHITE)
        # Subtle corner RPG status pips
        canvas.rect(4, 4, 3, 1, SILVER)
        canvas.px(4, 5, SILVER)
        canvas.rect(49, 4, 3, 1, SILVER)
        canvas.px(51, 5, SILVER)
        sprite = render_character_sprite(
            NOXSANS_DEFAULT_CFG,
            pose="laptop",
            expression="calm",
            bob_y=bob_y,
            blink=blink,
            show_bg=False,
        )
        canvas.blit(sprite, 4, 4)
        frames.append(canvas)

    return save_animated_svg(
        frames,
        out_path,
        frame_durations_ms=[900, 750, 900, 180],
        scale=scale,
        title="NoxSans Idle Pixel Character",
        desc="Animated 4-frame idle pixel character with subtle breathing and blinking.",
    )


def _generate_sheet_svg(
    items: list[tuple[str, str]],
    cols: int,
    rows: int,
    mode: str,
    header_text: str,
    out_path: str | Path,
    scale: int = 3,
    title: str = "Sprite Sheet",
) -> Path:
    pad = 4
    header_h = 12
    tile_w = GRID
    tile_h = GRID
    label_h = 9
    total_w = cols * tile_w + (cols + 1) * pad
    total_h = header_h + rows * (tile_h + label_h) + (rows + 1) * pad

    sheet = PixelCanvas(total_w, total_h, bg=OBSIDIAN)
    sheet.draw_hud_frame(
        0, 0, total_w, total_h, bg=OBSIDIAN, border=ASH_MID, corner=SILVER
    )
    sheet.draw_text(header_text, 6, 4, WHITE, scale=1, letter_spacing=1, compact=True)
    sheet.rect(4, 11, total_w - 8, 1, GRAPHITE)

    for idx, (item_id, label) in enumerate(items):
        col = idx % cols
        row = idx // cols
        x = pad + col * (tile_w + pad)
        y = header_h + pad + row * (tile_h + label_h + pad)

        sheet.rect(x, y, tile_w, tile_h, CHARCOAL)
        sheet.outline_rect(x, y, tile_w, tile_h, GRAPHITE)

        pose_val = item_id if mode == "pose" else "seated"
        expr_val = item_id if mode == "expression" else "calm"
        sprite = render_character_sprite(
            NOXSANS_DEFAULT_CFG,
            pose=pose_val,
            expression=expr_val,
            show_bg=False,
        )
        sheet.blit(sprite, x, y)
        sheet.draw_text_centered(
            label,
            y + tile_h + 2,
            SILVER,
            scale=1,
            letter_spacing=1,
            compact=True,
            area_x=x,
            area_w=tile_w,
        )

    return sheet.save_svg(out_path, scale=scale, title=title)


def generate_poses_sheet_svg(out_path: str | Path, scale: int = 3) -> Path:
    return _generate_sheet_svg(
        POSES,
        cols=4,
        rows=2,
        mode="pose",
        header_text="CHARACTER POSES // 4X2 SPRITE SHEET",
        out_path=out_path,
        scale=scale,
        title="NoxSans 4x2 Character Pose Sprite Sheet",
    )


def generate_expressions_sheet_svg(out_path: str | Path, scale: int = 3) -> Path:
    return _generate_sheet_svg(
        EXPRESSIONS,
        cols=3,
        rows=3,
        mode="expression",
        header_text="EXPRESSIONS // 3X3 SPRITE SHEET",
        out_path=out_path,
        scale=scale,
        title="NoxSans 3x3 Character Expression Sprite Sheet",
    )
