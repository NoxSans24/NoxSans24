"""Generate 23 Modern Dark Editorial (Premium Sapphire Blue) vector SVGs for NOXSANS24.

Run from repository root:
    python generator/generate_editorial_profile.py
"""

from __future__ import annotations

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "profile"

# Verified Premium Sapphire Blue palette (WCAG AA/AAA)
BG = "#090D16"
SURFACE = "#101726"
CARD = "#141D30"
BORDER = "#1E2A42"
BORDER_HI = "#2B3B5C"
MUTED = "#94A3B8"
SILVER = "#CBD5E1"
WHITE = "#F8FAFC"
BLUE = "#3B82F6"
ICE = "#60A5FA"
SKY = "#93C5FD"
DEEP = "#172554"

FONT_SANS = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


def _save(filename: str, content: str) -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / filename
    path.write_text(content.strip() + "\n", encoding="utf-8")
    return path


def _svg_wrap(width: int, height: int, title: str, body: str, desc: str = "") -> str:
    d_tag = f"\n  <desc>{escape(desc)}</desc>" if desc else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" fill="none" role="img" aria-label="{escape(title)}">\n'
        f"  <title>{escape(title)}</title>{d_tag}\n"
        f"{body}\n"
        f"</svg>"
    )


# =========================================================================
# 1. HERO BANNER (860x248) - Editorial Typography + Animated Orbital Emblem
# =========================================================================

def make_hero_banner() -> str:
    body = f"""  <defs>
    <linearGradient id="sapphireSweep" x1="0" y1="0" x2="1" y2="0.4">
      <stop offset="0%" stop-color="{BG}" stop-opacity="0"/>
      <stop offset="48%" stop-color="{BG}" stop-opacity="0"/>
      <stop offset="78%" stop-color="{DEEP}" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="{BLUE}" stop-opacity="0.16"/>
    </linearGradient>
    <linearGradient id="topHairline" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{BORDER}" stop-opacity="0"/>
      <stop offset="22%" stop-color="{BLUE}" stop-opacity="0.9"/>
      <stop offset="68%" stop-color="{ICE}" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="{BORDER}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="coreGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{BLUE}" stop-opacity="0.28"/>
      <stop offset="65%" stop-color="{DEEP}" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="{BG}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="heroClip">
      <rect x="0.5" y="0.5" width="859" height="247" rx="14"/>
    </clipPath>
    <style>
      .orbit-cw {{ transform-origin: 716px 124px; animation: spinCW 22s linear infinite; }}
      .orbit-ccw {{ transform-origin: 716px 124px; animation: spinCCW 32s linear infinite; }}
      .pulse-dot {{ animation: pulseDot 2.8s ease-in-out infinite; }}
      .core-breath {{ animation: coreBreath 4.2s ease-in-out infinite; }}
      @keyframes spinCW {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
      @keyframes spinCCW {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(-360deg); }} }}
      @keyframes pulseDot {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @keyframes coreBreath {{ 0%, 100% {{ opacity: 0.72; }} 50% {{ opacity: 1; }} }}
      @media (prefers-reduced-motion: reduce) {{
        .orbit-cw, .orbit-ccw, .pulse-dot, .core-breath {{ animation: none; }}
      }}
    </style>
  </defs>

  <g clip-path="url(#heroClip)">
    <rect x="0.5" y="0.5" width="859" height="247" rx="14" fill="{BG}"/>
    <rect x="0" y="0" width="860" height="248" fill="url(#sapphireSweep)"/>
    <circle cx="716" cy="124" r="142" fill="url(#coreGlow)" class="core-breath"/>

    <!-- Subtle editorial corner hairlines -->
    <rect x="0" y="0" width="860" height="1.5" fill="url(#topHairline)"/>
    <line x1="48" y1="186" x2="510" y2="186" stroke="{BORDER}" stroke-width="1"/>

    <!-- Right-side clean geometric orbital schematic -->
    <g>
      <circle cx="716" cy="124" r="88" stroke="{BORDER}" stroke-width="1"/>
      <circle cx="716" cy="124" r="64" stroke="{BORDER_HI}" stroke-width="1"/>
      <g class="orbit-cw">
        <circle cx="716" cy="124" r="88" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="48 164 16 325" stroke-linecap="round"/>
        <circle cx="716" cy="36" r="3.5" fill="{ICE}"/>
        <circle cx="804" cy="124" r="2.5" fill="{SKY}"/>
      </g>
      <g class="orbit-ccw">
        <circle cx="716" cy="124" r="64" stroke="{ICE}" stroke-width="1.2" stroke-dasharray="26 110 10 256" stroke-linecap="round"/>
        <circle cx="652" cy="124" r="2.5" fill="{BLUE}"/>
      </g>

      <!-- Subtle hairline crosshair -->
      <line x1="612" y1="124" x2="640" y2="124" stroke="{BORDER_HI}" stroke-width="1"/>
      <line x1="792" y1="124" x2="820" y2="124" stroke="{BORDER_HI}" stroke-width="1"/>
      <line x1="716" y1="20" x2="716" y2="48" stroke="{BORDER_HI}" stroke-width="1"/>
      <line x1="716" y1="200" x2="716" y2="228" stroke="{BORDER_HI}" stroke-width="1"/>

      <!-- Center crisp monogram emblem -->
      <polygon points="716,86 749,105 749,143 716,162 683,143 683,105" fill="{SURFACE}" stroke="{ICE}" stroke-width="1.5"/>
      <polygon points="716,92 744,108 744,140 716,156 688,140 688,108" fill="{CARD}" stroke="{BORDER_HI}" stroke-width="0.8"/>
      <text x="716" y="131" fill="{WHITE}" font-family="{FONT_MONO}" font-size="22" font-weight="700" text-anchor="middle" letter-spacing="2">NX</text>
    </g>

    <!-- Left editorial typography column -->
    <text x="48" y="64" fill="{ICE}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" letter-spacing="1.8">NOXSANS24  /  INFORMATICS STUDENT</text>
    <text x="48" y="110" fill="{WHITE}" font-family="{FONT_SANS}" font-size="34" font-weight="700" letter-spacing="-0.6">Muhammad Ihsan Hanafi</text>
    <text x="48" y="140" fill="{SILVER}" font-family="{FONT_SANS}" font-size="15" font-weight="400">Software Developer  ·  Web &amp; Backend  ·  Cybersecurity</text>
    <text x="48" y="166" fill="{SKY}" font-family="{FONT_SANS}" font-size="13.5" font-weight="500">Engineering Intelligence, Building Possibilities.</text>

    <!-- Active status row -->
    <circle cx="53" cy="208" r="3.5" fill="{ICE}" class="pulse-dot"/>
    <text x="66" y="212" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11" font-weight="500" letter-spacing="0.9">ACTIVE TRACKS: GOLANG · WEB · DBMS · BACKEND</text>
  </g>

  <rect x="0.5" y="0.5" width="859" height="247" rx="14" stroke="{BORDER}" stroke-width="1"/>"""
    return _svg_wrap(
        860,
        248,
        "Muhammad Ihsan Hanafi (NoxSans) Modern Dark Editorial Header",
        body,
        "Modern dark navy hero banner with sapphire blue orbital emblem and developer identity.",
    )


# =========================================================================
# 2. 4-COLUMN ACTIVE FOCUS STRIP (860x114)
# =========================================================================

def make_focus_strip() -> str:
    cols = [
        ("01", "Golang", "Services &amp; CLI tooling", "0s"),
        ("02", "Web Dev", "Next.js · Laravel · Node", "0.7s"),
        ("03", "DBMS", "MySQL · MongoDB", "1.4s"),
        ("04", "Backend", "APIs &amp; Architecture", "2.1s"),
    ]
    col_w = 215
    items = []
    for idx, (num, title, sub, delay) in enumerate(cols):
        x = idx * col_w
        sep = (
            f'<line x1="{x}" y1="22" x2="{x}" y2="92" stroke="{BORDER}" stroke-width="1"/>'
            if idx > 0
            else ""
        )
        items.append(
            f"""  {sep}
  <text x="{x + 24}" y="38" fill="{ICE}" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.2">{num}</text>
  <text x="{x + 24}" y="62" fill="{WHITE}" font-family="{FONT_SANS}" font-size="17" font-weight="600">{title}</text>
  <text x="{x + 24}" y="81" fill="{MUTED}" font-family="{FONT_SANS}" font-size="12">{sub}</text>
  <rect x="{x + 24}" y="94" width="167" height="2" rx="1" fill="{BORDER}"/>
  <rect x="{x + 24}" y="94" width="76" height="2" rx="1" fill="{BLUE}" class="bar-glide" style="animation-delay:{delay}"/>"""
        )

    body = f"""  <defs>
    <style>
      .bar-glide {{ animation: barPulse 3.6s ease-in-out infinite; }}
      @keyframes barPulse {{
        0%, 100% {{ opacity: 0.55; width: 48px; }}
        50% {{ opacity: 1; width: 122px; }}
      }}
      @media (prefers-reduced-motion: reduce) {{
        .bar-glide {{ animation: none; opacity: 0.9; width: 88px; }}
      }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="859" height="113" rx="12" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>
  <rect x="24" y="0.5" width="60" height="1.5" rx="0.75" fill="{BLUE}"/>
{"".join(items)}"""
    return _svg_wrap(860, 114, "Active Learning Tracks: Golang, Web Dev, DBMS, Backend", body)


# =========================================================================
# 3. 4 MODERN VECTOR PROJECT CARDS (412x188)
# =========================================================================

def _make_project_card(
    tag: str,
    title: str,
    desc1: str,
    desc2: str,
    pills: list[str],
    cta: str,
    motif_svg: str,
) -> str:
    pill_parts = []
    px = 24
    for p in pills:
        pw = max(46, len(p) * 7 + 18)
        pill_parts.append(
            f'  <rect x="{px}" y="138" width="{pw}" height="24" rx="6" fill="{CARD}" stroke="{BORDER_HI}" stroke-width="0.9"/>\n'
            f'  <text x="{px + pw / 2:.1f}" y="154" fill="{SKY}" font-family="{FONT_MONO}" font-size="10.5" font-weight="500" text-anchor="middle">{escape(p)}</text>'
        )
        px += pw + 8

    body = f"""  <defs>
    <linearGradient id="cardEdge" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{BLUE}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{ICE}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="411" height="187" rx="12" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>
  <rect x="24" y="0.5" width="96" height="2" rx="1" fill="url(#cardEdge)"/>

  <!-- Header meta + vector miniature -->
  <text x="24" y="34" fill="{ICE}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="1.4">{escape(tag)}</text>
  <g transform="translate(344, 18)">
    <rect x="0" y="0" width="44" height="44" rx="10" fill="{CARD}" stroke="{BORDER_HI}" stroke-width="1"/>
    {motif_svg}
  </g>

  <!-- Title & description -->
  <text x="24" y="68" fill="{WHITE}" font-family="{FONT_SANS}" font-size="19" font-weight="700" letter-spacing="-0.2">{escape(title)}</text>
  <text x="24" y="94" fill="{SILVER}" font-family="{FONT_SANS}" font-size="12.5">{escape(desc1)}</text>
  <text x="24" y="112" fill="{MUTED}" font-family="{FONT_SANS}" font-size="12.5">{escape(desc2)}</text>

  <!-- Stack pills & right CTA -->
{chr(10).join(pill_parts)}
  <text x="388" y="154" fill="{ICE}" font-family="{FONT_SANS}" font-size="12" font-weight="600" text-anchor="end">{escape(cta)}</text>"""
    return _svg_wrap(412, 188, f"{title} project card", body)


# =========================================================================
# 4. 8 SMOOTH VECTOR SKILL ICONS (24x24)
# =========================================================================

def _make_icon(filename: str, title: str, glyph: str) -> Path:
    body = (
        f'  <rect x="0.5" y="0.5" width="23" height="23" rx="6" fill="{SURFACE}" stroke="{BORDER_HI}" stroke-width="1"/>\n'
        f"  {glyph}"
    )
    return _save(filename, _svg_wrap(24, 24, title, body))


# =========================================================================
# 5. 6 SLEEK VECTOR SOCIAL BUTTONS (134x36)
# =========================================================================

def _make_social(filename: str, label: str, glyph: str) -> Path:
    body = (
        f'  <rect x="0.5" y="0.5" width="133" height="35" rx="8" fill="{SURFACE}" stroke="{BORDER_HI}" stroke-width="1"/>\n'
        f'  <g transform="translate(14, 9)" stroke="{ICE}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" fill="none">{glyph}</g>\n'
        f'  <text x="41" y="22.5" fill="{WHITE}" font-family="{FONT_SANS}" font-size="12.5" font-weight="600">{escape(label)}</text>'
    )
    return _save(filename, _svg_wrap(134, 36, f"{label} link button", body))


# =========================================================================
# 6. ARCADE BANNER, HAIRLINE DIVIDER, AND WAVE FOOTER
# =========================================================================

def make_arcade_banner() -> str:
    body = f"""  <defs>
    <style>
      .eq1 {{ animation: eqA 1.4s ease-in-out infinite; transform-origin: center bottom; }}
      .eq2 {{ animation: eqB 1.9s ease-in-out infinite; transform-origin: center bottom; }}
      .eq3 {{ animation: eqA 1.6s ease-in-out 0.3s infinite; transform-origin: center bottom; }}
      .eq4 {{ animation: eqB 1.3s ease-in-out 0.2s infinite; transform-origin: center bottom; }}
      .arc-dot {{ animation: arcPulse 2.4s ease-in-out infinite; }}
      @keyframes eqA {{ 0%, 100% {{ transform: scaleY(0.45); }} 50% {{ transform: scaleY(1); }} }}
      @keyframes eqB {{ 0%, 100% {{ transform: scaleY(1); }} 50% {{ transform: scaleY(0.35); }} }}
      @keyframes arcPulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
      @media (prefers-reduced-motion: reduce) {{
        .eq1, .eq2, .eq3, .eq4, .arc-dot {{ animation: none; }}
      }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="859" height="51" rx="10" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>
  <circle cx="26" cy="26" r="4" fill="{ICE}" class="arc-dot"/>
  <text x="42" y="30" fill="{WHITE}" font-family="{FONT_SANS}" font-size="14" font-weight="700" letter-spacing="0.4">Contribution Arcade</text>
  <text x="192" y="30" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11" letter-spacing="0.8">AUTO-SYNCED EVERY 12H  ·  BOMBERMAN &amp; SNAKE</text>
  <g fill="{BLUE}">
    <rect x="798" y="16" width="3.5" height="20" rx="1.75" class="eq1"/>
    <rect x="806" y="16" width="3.5" height="20" rx="1.75" class="eq2" fill="{ICE}"/>
    <rect x="814" y="16" width="3.5" height="20" rx="1.75" class="eq3"/>
    <rect x="822" y="16" width="3.5" height="20" rx="1.75" class="eq4" fill="{SKY}"/>
  </g>"""
    return _svg_wrap(860, 52, "Contribution Arcade live header", body)


def make_divider() -> str:
    body = f"""  <defs>
    <linearGradient id="divFade" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{BORDER}" stop-opacity="0"/>
      <stop offset="28%" stop-color="{BORDER}" stop-opacity="1"/>
      <stop offset="50%" stop-color="{BLUE}" stop-opacity="0.9"/>
      <stop offset="72%" stop-color="{BORDER}" stop-opacity="1"/>
      <stop offset="100%" stop-color="{BORDER}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <line x1="0" y1="5" x2="860" y2="5" stroke="url(#divFade)" stroke-width="1"/>
  <circle cx="430" cy="5" r="2.2" fill="{ICE}"/>"""
    return _svg_wrap(860, 10, "Editorial section divider", body)


def make_footer_wave() -> str:
    body = f"""  <defs>
    <clipPath id="footClip">
      <rect x="0.5" y="0.5" width="859" height="87" rx="12"/>
    </clipPath>
    <linearGradient id="waveBack" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{BLUE}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{DEEP}" stop-opacity="0.06"/>
    </linearGradient>
    <linearGradient id="waveFront" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{DEEP}" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="{BLUE}" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="{DEEP}" stop-opacity="0.55"/>
    </linearGradient>
    <style>
      .wave-slow {{ animation: waveDrift 14s ease-in-out infinite alternate; }}
      .wave-mid {{ animation: waveDriftR 10s ease-in-out infinite alternate; }}
      @keyframes waveDrift {{ from {{ transform: translateX(-28px); }} to {{ transform: translateX(28px); }} }}
      @keyframes waveDriftR {{ from {{ transform: translateX(22px); }} to {{ transform: translateX(-22px); }} }}
      @media (prefers-reduced-motion: reduce) {{
        .wave-slow, .wave-mid {{ animation: none; }}
      }}
    </style>
  </defs>
  <g clip-path="url(#footClip)">
    <rect x="0.5" y="0.5" width="859" height="87" rx="12" fill="{BG}"/>
    <path class="wave-slow" d="M-80,68 C110,44 260,82 460,60 C660,38 780,76 960,56 L960,104 L-80,104 Z" fill="url(#waveBack)"/>
    <path class="wave-mid" d="M-80,74 C140,86 300,52 500,72 C700,90 800,56 960,72 L960,104 L-80,104 Z" fill="url(#waveFront)"/>
    <text x="430" y="34" fill="{WHITE}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" text-anchor="middle" letter-spacing="3.5">NOXSANS</text>
    <text x="430" y="54" fill="{SKY}" font-family="{FONT_SANS}" font-size="12" font-weight="500" text-anchor="middle">Engineering Intelligence, Building Possibilities.</text>
  </g>
  <rect x="0.5" y="0.5" width="859" height="87" rx="12" stroke="{BORDER}" stroke-width="1"/>"""
    return _svg_wrap(860, 88, "NOXSANS modern dark editorial wave footer", body)


def main() -> None:
    files: list[Path] = []

    files.append(_save("hero-banner.svg", make_hero_banner()))
    files.append(_save("focus-strip.svg", make_focus_strip()))

    # 4 Project cards
    files.append(
        _save(
            "project-healthymeal.svg",
            _make_project_card(
                "01 · FRONT-END",
                "HealthyMeal",
                "Meal planning and nutrition front-end prototype",
                "with clean, accessible recipe exploration.",
                ["HTML", "Front-End"],
                "Open repository >",
                f'<circle cx="22" cy="22" r="11" stroke="{BORDER_HI}" stroke-width="3"/>'
                f'<path d="M22 11 A11 11 0 1 1 12.5 27.5" stroke="{ICE}" stroke-width="3" stroke-linecap="round"/>'
                f'<circle cx="22" cy="22" r="3" fill="{WHITE}"/>',
            ),
        )
    )
    files.append(
        _save(
            "project-student-prediction.svg",
            _make_project_card(
                "02 · DATA SCIENCE",
                "Student Prediction System",
                "Exploratory data analysis and predictive modeling",
                "experiments built with the Python data stack.",
                ["Python", "ML"],
                "Open repository >",
                f'<polyline points="9,30 17,22 24,26 35,13" stroke="{ICE}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<circle cx="17" cy="22" r="2.2" fill="{WHITE}"/>'
                f'<circle cx="24" cy="26" r="2.2" fill="{WHITE}"/>'
                f'<circle cx="35" cy="13" r="2.8" fill="{BLUE}" stroke="{WHITE}" stroke-width="1"/>',
            ),
        )
    )
    files.append(
        _save(
            "project-library.svg",
            _make_project_card(
                "03 · ARCHIVE SLOT",
                "Library Management System",
                "Structured catalog, borrowing records, and",
                "member administration workflow.",
                ["Repository slot"],
                "Browse repos >",
                f'<rect x="11" y="12" width="5" height="20" rx="1.5" fill="{BLUE}"/>'
                f'<rect x="19" y="16" width="5" height="16" rx="1.5" fill="{ICE}"/>'
                f'<rect x="27" y="10" width="5" height="22" rx="1.5" fill="{SKY}"/>',
            ),
        )
    )
    files.append(
        _save(
            "project-pos.svg",
            _make_project_card(
                "04 · COMMERCE SLOT",
                "POS Rumah Makan",
                "Point-of-sale order entry, menu handling,",
                "and receipt processing workflow.",
                ["Repository slot"],
                "Browse repos >",
                f'<rect x="12" y="10" width="20" height="24" rx="2.5" stroke="{ICE}" stroke-width="1.8"/>'
                f'<line x1="16" y1="16" x2="28" y2="16" stroke="{WHITE}" stroke-width="1.6" stroke-linecap="round"/>'
                f'<line x1="16" y1="22" x2="25" y2="22" stroke="{MUTED}" stroke-width="1.6" stroke-linecap="round"/>'
                f'<line x1="16" y1="28" x2="28" y2="28" stroke="{BLUE}" stroke-width="1.8" stroke-linecap="round"/>',
            ),
        )
    )

    # 8 Smooth vector skill icons
    s = f'stroke="{ICE}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    files.append(_make_icon("icon-code.svg", "Languages icon", f'<polyline points="9 8 5 12 9 16" {s}/><polyline points="15 8 19 12 15 16" {s}/><line x1="13" y1="7" x2="11" y2="17" {s}/>'))
    files.append(_make_icon("icon-web.svg", "Web icon", f'<circle cx="12" cy="12" r="6.5" {s}/><line x1="5.8" y1="12" x2="18.2" y2="12" {s}/><ellipse cx="12" cy="12" rx="3" ry="6.5" {s}/>'))
    files.append(_make_icon("icon-db.svg", "Database icon", f'<ellipse cx="12" cy="7.5" rx="6" ry="2.2" {s}/><path d="M6 7.5v9c0 1.2 2.7 2.2 6 2.2s6-1 6-2.2v-9" {s}/><path d="M6 12c0 1.2 2.7 2.2 6 2.2s6-1 6-2.2" {s}/>'))
    files.append(_make_icon("icon-deploy.svg", "Deploy tools icon", f'<rect x="6" y="6" width="12" height="5" rx="1.2" {s}/><rect x="6" y="13" width="12" height="5" rx="1.2" {s}/><circle cx="9" cy="8.5" r="0.9" fill="{WHITE}"/><circle cx="9" cy="15.5" r="0.9" fill="{WHITE}"/>'))
    files.append(_make_icon("icon-data.svg", "Data science icon", f'<polyline points="6 16 10 11 13.5 13.5 18 8" {s}/><line x1="6" y1="18.5" x2="18" y2="18.5" {s}/>'))
    files.append(_make_icon("icon-design.svg", "Design tools icon", f'<path d="M12 5l6 6-7 7H5v-6l7-7z" {s}/><line x1="10" y1="7" x2="17" y2="14" {s}/>'))
    files.append(_make_icon("icon-hardware.svg", "Hardware icon", f'<rect x="8" y="8" width="8" height="8" rx="1.4" {s}/><line x1="10" y1="5.5" x2="10" y2="8" {s}/><line x1="14" y1="5.5" x2="14" y2="8" {s}/><line x1="10" y1="16" x2="10" y2="18.5" {s}/><line x1="14" y1="16" x2="14" y2="18.5" {s}/>'))
    files.append(_make_icon("icon-gaming.svg", "Gaming icon", f'<rect x="5.5" y="8.5" width="13" height="7" rx="3" {s}/><line x1="8.5" y1="12" x2="11.5" y2="12" {s}/><line x1="10" y1="10.5" x2="10" y2="13.5" {s}/><circle cx="15" cy="11.2" r="0.8" fill="{WHITE}"/><circle cx="16.5" cy="12.8" r="0.8" fill="{ICE}"/>'))

    # 6 Sleek social buttons
    files.append(_make_social("social-github.svg", "GitHub", '<path d="M9 17c-4 1.2-4-2-6-2.5m12 4.5v-3.2a2.8 2.8 0 0 0-.8-2.2c2.6-.3 5.3-1.3 5.3-5.8a4.5 4.5 0 0 0-1.2-3.1 4.2 4.2 0 0 0-.1-3.1s-1-.3-3.2 1.2a11 11 0 0 0-5.8 0C6 1.3 5 1.6 5 1.6a4.2 4.2 0 0 0-.1 3.1A4.5 4.5 0 0 0 3.7 7.8c0 4.5 2.7 5.5 5.3 5.8A2.8 2.8 0 0 0 8.2 15.8V19" transform="scale(0.92)"/>'))
    files.append(_make_social("social-linkedin.svg", "LinkedIn", '<rect x="1.5" y="1.5" width="15" height="15" rx="2.5"/><line x1="5.5" y1="7.5" x2="5.5" y2="13"/><circle cx="5.5" cy="5" r="0.8" fill="#60A5FA"/><path d="M9.5 13V7.5M9.5 10a2.5 2.5 0 0 1 5 0v3"/>'))
    files.append(_make_social("social-discord.svg", "Discord", '<rect x="1.5" y="4" width="15" height="10" rx="4"/><circle cx="6.5" cy="9" r="1.2" fill="#60A5FA"/><circle cx="11.5" cy="9" r="1.2" fill="#60A5FA"/>'))
    files.append(_make_social("social-instagram.svg", "Instagram", '<rect x="1.5" y="1.5" width="15" height="15" rx="4"/><circle cx="9" cy="9" r="3.4"/><circle cx="13.2" cy="4.8" r="0.8" fill="#60A5FA"/>'))
    files.append(_make_social("social-tiktok.svg", "TikTok", '<path d="M11 2v9.5a3.5 3.5 0 1 1-3-3.46"/><path d="M11 5c1 1.8 2.8 2.8 4.8 3"/>'))
    files.append(_make_social("social-email.svg", "Email", '<rect x="1.5" y="3.5" width="15" height="11" rx="2"/><polyline points="2 4.5 9 10 16 4.5"/>'))

    # Banner, divider, footer
    files.append(_save("arcade-banner.svg", make_arcade_banner()))
    files.append(_save("divider.svg", make_divider()))
    files.append(_save("footer-wave.svg", make_footer_wave()))

    print(f"Generated {len(files)} editorial SVGs:")
    for f in files:
        print(f"  - {f.relative_to(ROOT).as_posix()} ({f.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
