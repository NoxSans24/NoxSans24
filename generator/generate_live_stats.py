"""Generate 4 self-made Premium Sapphire Blue SVGs from real GitHub GraphQL telemetry:

- assets/profile/stats-overview.svg   (860x196)
- assets/profile/stats-languages.svg  (860x164)
- assets/profile/arcade-snake.svg     (860x218)
- assets/profile/arcade-chomper.svg   (860x218)

Usage:
    python generator/generate_live_stats.py --username NoxSans24
    python generator/generate_live_stats.py --input path/to/gh-data.json
"""

from __future__ import annotations

import argparse
import json
import math
import os
import subprocess
import urllib.request
from collections import OrderedDict
from datetime import datetime
from html import escape
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "profile"

# Verified Premium Sapphire Blue palette (WCAG AA/AAA)
BG = "#090D16"
SURFACE = "#101726"
CARD = "#141D30"
CELL_NONE = "#131B2E"
BORDER = "#1E2A42"
BORDER_HI = "#2B3B5C"
MUTED = "#94A3B8"
SILVER = "#CBD5E1"
WHITE = "#F8FAFC"
DEEP = "#172554"
ROYAL = "#1D4ED8"
BLUE = "#3B82F6"
ICE = "#60A5FA"
SKY = "#93C5FD"

FONT_SANS = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"

LEVEL_COLORS = {
    "NONE": CELL_NONE,
    "FIRST_QUARTILE": DEEP,
    "SECOND_QUARTILE": ROYAL,
    "THIRD_QUARTILE": BLUE,
    "FOURTH_QUARTILE": ICE,
}

LANG_PALETTE = (BLUE, ICE, SKY, "#2563EB", "#64748B", "#475569")

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    name
    followers { totalCount }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, orderBy: {field: UPDATED_AT, direction: DESC}) {
      totalCount
      nodes {
        name
        isPrivate
        updatedAt
        stargazerCount
        primaryLanguage { name }
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
        defaultBranchRef {
          target {
            ... on Commit {
              history(first: 1) {
                totalCount
                nodes { messageHeadline committedDate }
              }
            }
          }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      totalRepositoryContributions
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            contributionLevel
          }
        }
      }
    }
  }
}
"""


def fetch_github_data(username: str) -> dict[str, Any]:
    """Fetch GraphQL user telemetry via GITHUB_TOKEN or local gh CLI fallback."""
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": username}}).encode("utf-8")
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=payload,
            headers={
                "Authorization": f"bearer {token}",
                "Content-Type": "application/json",
                "User-Agent": "noxsans-profile-generator",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        if "errors" in data:
            raise RuntimeError(f"GitHub GraphQL error: {data['errors']}")
        return data

    proc = subprocess.run(
        ["gh", "api", "graphql", "-f", f"login={username}", "-f", f"query={GRAPHQL_QUERY}"],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(proc.stdout)


def parse_metrics(raw: dict[str, Any]) -> dict[str, Any]:
    user = raw["data"]["user"]
    repos = [r for r in user["repositories"]["nodes"] if not r["isPrivate"]]
    cc = user["contributionsCollection"]
    cal = cc["contributionCalendar"]
    weeks = cal["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]

    active_days = 0
    longest_streak = 0
    run = 0
    best_day = {"date": "N/A", "count": 0}
    for d in days:
        cnt = int(d["contributionCount"])
        if cnt > 0:
            active_days += 1
            run += 1
            if run > longest_streak:
                longest_streak = run
            if cnt > best_day["count"]:
                best_day = {"date": d["date"], "count": cnt}
        else:
            run = 0

    current_streak = 0
    for idx in range(len(days) - 1, -1, -1):
        if int(days[idx]["contributionCount"]) > 0:
            current_streak += 1
        elif idx < len(days) - 1:
            break

    # Aggregate top languages across public non-fork repos
    lang_bytes: dict[str, int] = {}
    for repo in repos:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            lang_bytes[name] = lang_bytes.get(name, 0) + int(edge["size"])
    total_bytes = max(1, sum(lang_bytes.values()))
    top_langs = [
        (name, size, (size * 100.0) / total_bytes)
        for name, size in sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)[:6]
    ]

    # Monthly buckets for last 12 months
    monthly: OrderedDict[str, int] = OrderedDict()
    for d in days:
        ym = d["date"][:7]
        monthly[ym] = monthly.get(ym, 0) + int(d["contributionCount"])
    monthly_list = list(monthly.items())[-12:]

    # Recent shipped public engineering repos (exclude meta profile repo)
    recent_repos = []
    for repo in repos:
        if repo["name"].lower() == raw["data"]["user"].get("login", "noxsans24").lower() or repo["name"] == "NoxSans24":
            continue
        hist = (repo.get("defaultBranchRef") or {}).get("target", {}).get("history", {})
        nodes = hist.get("nodes") or []
        headline = nodes[0]["messageHeadline"] if nodes else "Updated repository"
        recent_repos.append({
            "name": repo["name"],
            "lang": (repo.get("primaryLanguage") or {}).get("name") or "Code",
            "commits": int(hist.get("totalCount") or 0),
            "updated": (repo.get("updatedAt") or "")[:10],
            "headline": headline,
        })

    return {
        "total_contribs": int(cal["totalContributions"]),
        "commits": int(cc["totalCommitContributions"]),
        "prs": int(cc["totalPullRequestContributions"]),
        "issues": int(cc["totalIssueContributions"]),
        "pub_repos": len(repos),
        "stars": sum(int(r["stargazerCount"]) for r in repos),
        "followers": int(user["followers"]["totalCount"]),
        "active_days": active_days,
        "current_streak": current_streak,
        "longest_streak": longest_streak,
        "best_day": best_day,
        "top_langs": top_langs,
        "monthly": monthly_list,
        "weeks": weeks,
        "recent_repos": recent_repos[:4],
    }


def _svg_wrap(w: int, h: int, title: str, body: str, desc: str = "") -> str:
    d_tag = f"\n  <desc>{escape(desc)}</desc>" if desc else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="{escape(title)}">\n'
        f"  <title>{escape(title)}</title>{d_tag}\n"
        f"{body}\n"
        f"</svg>\n"
    )


def _fmt_month(ym: str) -> str:
    try:
        return datetime.strptime(ym, "%Y-%m").strftime("%b").upper()
    except ValueError:
        return ym


# =========================================================================
# 1. STATS OVERVIEW (860x196)
# =========================================================================

def build_stats_overview(m: dict[str, Any]) -> str:
    radius = 40
    circ = 2.0 * math.pi * radius
    # Visual ring arc proportional to current streak vs longest (min 28% so ring looks intentional)
    ratio = min(1.0, max(0.28, m["current_streak"] / max(1, m["longest_streak"])))
    dash_filled = circ * ratio
    dash_gap = circ - dash_filled

    kpis = [
        (24, 54, "CONTRIBUTIONS", f'{m["total_contribs"]:,}', "Last 12 months"),
        (240, 54, "COMMITS", f'{m["commits"]:,}', "Public activity"),
        (24, 120, "PUBLIC REPOS", str(m["pub_repos"]), f'{m["stars"]} stars total'),
        (240, 120, "ISSUES · FOLLOWERS", f'{m["issues"]} · {m["followers"]}', "Community &amp; logs"),
    ]
    kpi_svg = []
    for x, y, lbl, val, sub in kpis:
        kpi_svg.append(
            f'  <rect x="{x}" y="{y}" width="204" height="56" rx="8" fill="{CARD}" stroke="{BORDER}" stroke-width="1"/>\n'
            f'  <text x="{x + 14}" y="{y + 20}" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" letter-spacing="0.9">{lbl}</text>\n'
            f'  <text x="{x + 14}" y="{y + 44}" fill="{WHITE}" font-family="{FONT_SANS}" font-size="22" font-weight="700">{val}</text>\n'
            f'  <text x="{x + 190}" y="{y + 43}" fill="{SKY}" font-family="{FONT_MONO}" font-size="9.5" text-anchor="end">{sub}</text>'
        )

    best_date = m["best_day"]["date"]
    best_count = m["best_day"]["count"]

    body = f"""  <defs>
    <linearGradient id="topBlue" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{BLUE}" stop-opacity="0"/>
      <stop offset="30%" stop-color="{BLUE}" stop-opacity="0.95"/>
      <stop offset="70%" stop-color="{ICE}" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="{BLUE}" stop-opacity="0"/>
    </linearGradient>
    <style>
      .ring-anim {{ stroke-dasharray: {dash_filled:.1f} {dash_gap:.1f}; animation: ringDraw 1.6s ease-out both; }}
      .ring-pulse {{ animation: softPulse 3.4s ease-in-out infinite; }}
      @keyframes ringDraw {{ from {{ stroke-dasharray: 0 {circ:.1f}; }} to {{ stroke-dasharray: {dash_filled:.1f} {dash_gap:.1f}; }} }}
      @keyframes softPulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.4; }} }}
      @media (prefers-reduced-motion: reduce) {{
        .ring-anim, .ring-pulse {{ animation: none; }}
      }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="859" height="195" rx="14" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>
  <rect x="24" y="0.5" width="812" height="1.5" fill="url(#topBlue)"/>

  <!-- Left header -->
  <circle cx="30" cy="30" r="3" fill="{ICE}" class="ring-pulse"/>
  <text x="41" y="34" fill="{ICE}" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.4">SYSTEM TELEMETRY</text>
  <text x="444" y="34" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10" text-anchor="end">LIVE · GITHUB GRAPHQL</text>

  <!-- 2x2 KPI cards -->
{chr(10).join(kpi_svg)}

  <!-- Divider -->
  <line x1="468" y1="22" x2="468" y2="174" stroke="{BORDER}" stroke-width="1"/>

  <!-- Right Streak column -->
  <text x="492" y="34" fill="{ICE}" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.4">CONTRIBUTION STREAK</text>
  <text x="836" y="34" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10" text-anchor="end">NOXSANS24</text>

  <!-- Flanking metric: Longest -->
  <text x="546" y="88" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9.5" text-anchor="middle" letter-spacing="1">LONGEST</text>
  <text x="546" y="114" fill="{WHITE}" font-family="{FONT_SANS}" font-size="22" font-weight="700" text-anchor="middle">{m["longest_streak"]}d</text>
  <text x="546" y="131" fill="{SKY}" font-family="{FONT_MONO}" font-size="9.5" text-anchor="middle">record</text>

  <!-- Center sapphire ring: Current Streak -->
  <g transform="translate(664, 102)">
    <circle cx="0" cy="0" r="{radius}" stroke="{CARD}" stroke-width="8"/>
    <circle cx="0" cy="0" r="{radius}" stroke="{BORDER_HI}" stroke-width="8" stroke-opacity="0.35"/>
    <circle cx="0" cy="0" r="{radius}" stroke="{BLUE}" stroke-width="8" stroke-linecap="round"
            transform="rotate(-90)" class="ring-anim"/>
    <text x="0" y="6" fill="{WHITE}" font-family="{FONT_SANS}" font-size="24" font-weight="700" text-anchor="middle">{m["current_streak"]}</text>
    <text x="0" y="21" fill="{ICE}" font-family="{FONT_MONO}" font-size="8.5" font-weight="600" text-anchor="middle" letter-spacing="1">CURRENT</text>
  </g>

  <!-- Flanking metric: Active Days -->
  <text x="782" y="88" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9.5" text-anchor="middle" letter-spacing="1">ACTIVE</text>
  <text x="782" y="114" fill="{WHITE}" font-family="{FONT_SANS}" font-size="22" font-weight="700" text-anchor="middle">{m["active_days"]}d</text>
  <text x="782" y="131" fill="{SKY}" font-family="{FONT_MONO}" font-size="9.5" text-anchor="middle">last 12m</text>

  <!-- Best day footer pill -->
  <rect x="492" y="150" width="344" height="26" rx="6" fill="{CARD}" stroke="{BORDER}" stroke-width="1"/>
  <text x="664" y="167" fill="{SILVER}" font-family="{FONT_MONO}" font-size="10.5" text-anchor="middle">Best Day: <tspan fill="{ICE}" font-weight="600">{best_count} contributions</tspan> ({best_date})</text>"""
    return _svg_wrap(
        860,
        196,
        "NoxSans24 System Telemetry and Contribution Streak",
        body,
        f"Live GitHub telemetry: {m['total_contribs']} contributions, {m['commits']} commits, {m['pub_repos']} public repos, {m['current_streak']}-day current streak.",
    )


# =========================================================================
# 2. LANGUAGES & 12-MONTH ACTIVITY CURVE (860x164)
# =========================================================================

def build_stats_languages(m: dict[str, Any]) -> str:
    langs = m["top_langs"]
    bar_x, bar_y, bar_w, bar_h = 24, 54, 420, 12
    total_pct = sum(p for _, _, p in langs) or 1.0

    bar_segs = []
    cx = float(bar_x)
    for idx, (name, _sz, pct) in enumerate(langs):
        seg_w = (pct / total_pct) * bar_w
        color = LANG_PALETTE[idx % len(LANG_PALETTE)]
        # Keep clipped clean inside rounded bar mask
        bar_segs.append(
            f'    <rect x="{cx:.1f}" y="{bar_y}" width="{seg_w + 0.5:.1f}" height="{bar_h}" fill="{color}"/>'
        )
        cx += seg_w

    legend_svg = []
    for idx, (name, _sz, pct) in enumerate(langs):
        col = idx % 2
        row = idx // 2
        lx = 24 + col * 218
        ly = 90 + row * 22
        color = LANG_PALETTE[idx % len(LANG_PALETTE)]
        legend_svg.append(
            f'  <circle cx="{lx + 5}" cy="{ly - 4}" r="4.5" fill="{color}"/>\n'
            f'  <text x="{lx + 16}" y="{ly}" fill="{WHITE}" font-family="{FONT_SANS}" font-size="12" font-weight="500">{escape(name)}</text>\n'
            f'  <text x="{lx + 198}" y="{ly}" fill="{MUTED}" font-family="{FONT_MONO}" font-size="11" text-anchor="end">{pct:.1f}%</text>'
        )

    # Monthly activity curve on right half
    monthly = m["monthly"]
    gx, gy, gw, gh = 496, 52, 336, 76
    max_val = max(1, max((v for _, v in monthly), default=1))
    peak_idx = max(range(len(monthly)), key=lambda i: monthly[i][1]) if monthly else 0
    peak_ym, peak_val = monthly[peak_idx] if monthly else ("", 0)

    pts: list[tuple[float, float]] = []
    step_x = gw / max(1, len(monthly) - 1)
    for idx, (_ym, val) in enumerate(monthly):
        px = gx + idx * step_x
        py = gy + gh - (val / max_val) * (gh - 8)
        pts.append((px, py))

    poly_str = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    area_str = (
        f"M {gx:.1f},{gy + gh:.1f} "
        + " ".join(f"L {px:.1f},{py:.1f}" for px, py in pts)
        + f" L {gx + gw:.1f},{gy + gh:.1f} Z"
    )

    grid_lines = []
    for gfrac in (0.0, 0.5, 1.0):
        ly = gy + gfrac * gh
        grid_lines.append(f'  <line x1="{gx}" y1="{ly:.1f}" x2="{gx + gw}" y2="{ly:.1f}" stroke="{BORDER}" stroke-width="1" stroke-dasharray="3 4"/>')

    month_labels = []
    for idx, (ym, _val) in enumerate(monthly):
        if idx in (0, 3, 6, 9, len(monthly) - 1):
            px = gx + idx * step_x
            anchor = "start" if idx == 0 else ("end" if idx == len(monthly) - 1 else "middle")
            month_labels.append(
                f'  <text x="{px:.1f}" y="{gy + gh + 18}" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9.5" text-anchor="{anchor}">{_fmt_month(ym)}</text>'
            )

    peak_pt = pts[peak_idx] if pts else (gx, gy + gh)
    dot_nodes = [
        f'  <circle cx="{px:.1f}" cy="{py:.1f}" r="2.2" fill="{SKY}"/>'
        for i, (px, py) in enumerate(pts)
        if i != peak_idx and monthly[i][1] > 0
    ]

    body = f"""  <defs>
    <clipPath id="langBarClip">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="6"/>
    </clipPath>
    <linearGradient id="areaSapphire" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{BLUE}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="{DEEP}" stop-opacity="0.02"/>
    </linearGradient>
    <style>
      .curve-draw {{ stroke-dasharray: 640; stroke-dashoffset: 0; animation: drawCurve 1.8s ease-out both; }}
      @keyframes drawCurve {{ from {{ stroke-dashoffset: 640; }} to {{ stroke-dashoffset: 0; }} }}
      @media (prefers-reduced-motion: reduce) {{ .curve-draw {{ animation: none; }} }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="859" height="163" rx="14" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>

  <!-- Left: Languages -->
  <text x="24" y="34" fill="{ICE}" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.4">LANGUAGE DISTRIBUTION</text>
  <text x="444" y="34" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10" text-anchor="end">PUBLIC REPOS</text>
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="6" fill="{CARD}"/>
  <g clip-path="url(#langBarClip)">
{chr(10).join(bar_segs)}
  </g>
{chr(10).join(legend_svg)}

  <!-- Divider -->
  <line x1="468" y1="22" x2="468" y2="142" stroke="{BORDER}" stroke-width="1"/>

  <!-- Right: Monthly Activity Curve -->
  <text x="492" y="34" fill="{ICE}" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.4">ACTIVITY CURVE</text>
  <text x="836" y="34" fill="{SKY}" font-family="{FONT_MONO}" font-size="10" text-anchor="end">PEAK: {peak_val}/MO ({_fmt_month(peak_ym)})</text>
{chr(10).join(grid_lines)}
  <path d="{area_str}" fill="url(#areaSapphire)"/>
  <polyline points="{poly_str}" stroke="{BLUE}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" fill="none" class="curve-draw"/>
{chr(10).join(dot_nodes)}
  <circle cx="{peak_pt[0]:.1f}" cy="{peak_pt[1]:.1f}" r="5" fill="{BLUE}" stroke="{WHITE}" stroke-width="1.5"/>
{chr(10).join(month_labels)}"""
    return _svg_wrap(
        860,
        164,
        "NoxSans24 Top Languages and 12-Month Activity Curve",
        body,
    )


# =========================================================================
# 3. SELF-MADE ANIMATED SAPPHIRE SNAKE ARCADE (860x218)
# =========================================================================

def _compute_grid_geometry(weeks_count: int) -> tuple[float, float, float, float]:
    # Fit cleanly inside 812px horizontal zone (x=24..836)
    cell = 11.8
    gap = 3.2
    pitch = cell + gap
    grid_w = weeks_count * pitch - gap
    start_x = (860.0 - grid_w) / 2.0
    start_y = 66.0
    return start_x, start_y, cell, pitch


def build_arcade_snake(m: dict[str, Any]) -> str:
    weeks = m["weeks"]
    start_x, start_y, cell, pitch = _compute_grid_geometry(len(weeks))

    # Collect active cells in natural serpentine order (top->down even cols, bottom->up odd cols)
    active_coords: list[tuple[int, int, str]] = []
    for wi, week in enumerate(weeks):
        days = week["contributionDays"]
        row_indices = range(len(days)) if wi % 2 == 0 else range(len(days) - 1, -1, -1)
        for di in row_indices:
            d = days[di]
            if int(d["contributionCount"]) > 0:
                active_coords.append((wi, di, d["date"]))

    # Build clean orthogonal serpentine route connecting active cells
    # Anchor start at left edge and end at right edge
    path_pts: list[tuple[float, float]] = [(start_x + cell / 2, start_y + 3 * pitch + cell / 2)]
    cell_hit_pct: dict[tuple[int, int], float] = {}

    if active_coords:
        # Use active cells directly + gentle sweep across empty spans
        route_nodes: list[tuple[int, int]] = [(0, 3)]
        for wi, di, _dt in active_coords:
            prev_w, prev_d = route_nodes[-1]
            if wi != prev_w:
                # Corner turn at previous row first for crisp orthogonal feel
                route_nodes.append((wi, prev_d))
            if (wi, di) != route_nodes[-1]:
                route_nodes.append((wi, di))
        route_nodes.append((len(weeks) - 1, 3))

        # Deduplicate adjacent identical nodes
        dedup: list[tuple[int, int]] = []
        for n in route_nodes:
            if not dedup or dedup[-1] != n:
                dedup.append(n)

        total_steps = max(1, len(dedup) - 1)
        path_pts = [
            (start_x + wi * pitch + cell / 2, start_y + di * pitch + cell / 2)
            for wi, di in dedup
        ]
        for idx, (wi, di) in enumerate(dedup):
            if (wi, di) not in cell_hit_pct:
                cell_hit_pct[(wi, di)] = (idx / total_steps) * 92.0
    else:
        path_pts.append((start_x + (len(weeks) - 1) * pitch + cell / 2, start_y + 3 * pitch + cell / 2))

    # Build CSS @keyframes for snake movement
    kf_lines = []
    n_pts = len(path_pts)
    for i, (px, py) in enumerate(path_pts):
        pct = (i / max(1, n_pts - 1)) * 92.0
        kf_lines.append(f"        {pct:.2f}% {{ transform: translate({px:.1f}px, {py:.1f}px); }}")
    # Hold briefly then reset invisibly
    kf_lines.append(f"        100% {{ transform: translate({path_pts[-1][0]:.1f}px, {path_pts[-1][1]:.1f}px); }}")

    cell_rects = []
    eat_css = []
    eat_idx = 0
    for wi, week in enumerate(weeks):
        for di, d in enumerate(week["contributionDays"]):
            cx = start_x + wi * pitch
            cy = start_y + di * pitch
            lvl = d["contributionLevel"]
            col = LEVEL_COLORS.get(lvl, CELL_NONE)
            if int(d["contributionCount"]) > 0 and (wi, di) in cell_hit_pct:
                hp = cell_hit_pct[(wi, di)]
                cls = f"ec{eat_idx}"
                eat_idx += 1
                eat_css.append(
                    f"      @keyframes k{cls} {{ 0%, {max(0.0, hp - 0.5):.2f}% {{ opacity: 1; }} "
                    f"{hp + 0.6:.2f}%, 94% {{ opacity: 0.14; }} 99%, 100% {{ opacity: 1; }} }}"
                    f" .{cls} {{ animation: k{cls} 16s linear infinite; }}"
                )
                cell_rects.append(
                    f'  <rect x="{cx:.1f}" y="{cy:.1f}" width="{cell}" height="{cell}" rx="2.5" fill="{col}" class="eaten {cls}"/>'
                )
            else:
                cell_rects.append(
                    f'  <rect x="{cx:.1f}" y="{cy:.1f}" width="{cell}" height="{cell}" rx="2.5" fill="{col}"/>'
                )

    # Intensity legend on top-right
    legend_colors = (CELL_NONE, DEEP, ROYAL, BLUE, ICE)
    leg_svg = [
        f'  <text x="720" y="34" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9.5" text-anchor="end">Less</text>'
    ]
    for i, lc in enumerate(legend_colors):
        leg_svg.append(f'  <rect x="{728 + i * 14}" y="25" width="10" height="10" rx="2" fill="{lc}"/>')
    leg_svg.append(f'  <text x="804" y="34" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9.5">More</text>')

    # Snake segments (head + 4 trailing segments using negative animation-delay)
    seg_specs = [
        (WHITE, 5.8, "0s", ICE, 1.4),
        (ICE, 5.2, "-0.22s", "none", 0),
        (BLUE, 4.7, "-0.44s", "none", 0),
        (ROYAL, 4.2, "-0.66s", "none", 0),
        (DEEP, 3.6, "-0.88s", "none", 0),
    ]
    snake_svg = []
    for fill, r, delay, stroke, sw in seg_specs:
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke != "none" else ""
        snake_svg.append(
            f'  <circle cx="0" cy="0" r="{r}" fill="{fill}"{st} class="snake-seg" style="animation-delay:{delay}"/>'
        )

    body = f"""  <defs>
    <style>
      .snake-seg {{ animation: snakeMove 16s linear infinite; }}
      .snake-dot {{ animation: dotBlink 2.6s ease-in-out infinite; }}
      @keyframes dotBlink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @keyframes snakeMove {{
{chr(10).join(kf_lines)}
      }}
{chr(10).join(eat_css)}
      @media (prefers-reduced-motion: reduce) {{
        .snake-seg {{ display: none; }}
        .eaten, .snake-dot {{ animation: none !important; opacity: 1 !important; }}
      }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="859" height="217" rx="14" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>

  <!-- HUD Header -->
  <circle cx="30" cy="30" r="3.5" fill="{ICE}" class="snake-dot"/>
  <text x="42" y="34" fill="{WHITE}" font-family="{FONT_SANS}" font-size="13.5" font-weight="700">Sapphire Snake Run</text>
  <text x="190" y="34" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">{m["total_contribs"]} CONTRIBUTIONS · {m["active_days"]} ACTIVE DAYS</text>
{chr(10).join(leg_svg)}

  <!-- Subtle inner stage -->
  <rect x="20" y="54" width="820" height="128" rx="10" fill="{BG}" stroke="{BORDER}" stroke-width="1"/>
{chr(10).join(cell_rects)}

  <!-- Animated 5-segment Sapphire Snake -->
{chr(10).join(snake_svg)}

  <!-- Footer legend -->
  <text x="24" y="201" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9.5">CUSTOM SVG ENGINE · LIVE GITHUB CONTRIBUTION CALENDAR</text>
  <text x="836" y="201" fill="{SKY}" font-family="{FONT_MONO}" font-size="9.5" text-anchor="end">AUTO-UPDATED EVERY 12H</text>"""
    return _svg_wrap(
        860,
        218,
        "NoxSans24 Self-Made Sapphire Snake Contribution Arcade",
        body,
    )


# =========================================================================
# 4. SELF-MADE ANIMATED CONTRIBUTION CHOMPER ARCADE (860x218)
# =========================================================================

def build_arcade_chomper(m: dict[str, Any]) -> str:
    weeks = m["weeks"]
    start_x, start_y, cell, pitch = _compute_grid_geometry(len(weeks))

    # Build clean horizontal serpentine row sweep across rows 0..6
    n_cols = len(weeks)
    left_x = start_x + cell / 2
    right_x = start_x + (n_cols - 1) * pitch + cell / 2

    # Pick up to 4 active-rich rows so animation feels brisk and engaging
    row_counts = [
        sum(1 for w in weeks if di < len(w["contributionDays"]) and int(w["contributionDays"][di]["contributionCount"]) > 0)
        for di in range(7)
    ]
    active_rows = [i for i, c in enumerate(row_counts) if c > 0]
    if not active_rows:
        active_rows = [3]

    # Build keyframe positions sweeping active rows left->right, right->left
    sweep_pts: list[tuple[float, float, float]] = []  # (x, y, rotDeg)
    row_hits: dict[int, tuple[float, float, bool]] = {}  # row -> (startPct, endPct, ltr)
    n_rows = len(active_rows)
    span_pct = 90.0 / n_rows
    for idx, ri in enumerate(active_rows):
        ry = start_y + ri * pitch + cell / 2
        ltr = (idx % 2 == 0)
        sp = idx * span_pct
        ep = sp + span_pct * 0.92
        x0, x1 = (left_x, right_x) if ltr else (right_x, left_x)
        rot = 0.0 if ltr else 180.0
        sweep_pts.append((x0, ry, rot))
        sweep_pts.append((x1, ry, rot))
        row_hits[ri] = (sp, ep, ltr)

    kf_lines = []
    for idx, ri in enumerate(active_rows):
        sp, ep, ltr = row_hits[ri]
        ry = start_y + ri * pitch + cell / 2
        x0, x1 = (left_x, right_x) if ltr else (right_x, left_x)
        rot = 0 if ltr else 180
        kf_lines.append(f"        {sp:.2f}% {{ transform: translate({x0:.1f}px, {ry:.1f}px) rotate({rot}deg); }}")
        kf_lines.append(f"        {ep:.2f}% {{ transform: translate({x1:.1f}px, {ry:.1f}px) rotate({rot}deg); }}")
    # Hold final position cleanly
    last_ri = active_rows[-1]
    last_sp, last_ep, last_ltr = row_hits[last_ri]
    last_y = start_y + last_ri * pitch + cell / 2
    last_x = right_x if last_ltr else left_x
    kf_lines.append(f"        100% {{ transform: translate({last_x:.1f}px, {last_y:.1f}px) rotate({0 if last_ltr else 180}deg); }}")

    cell_rects = []
    eat_css = []
    e_idx = 0
    for wi, week in enumerate(weeks):
        for di, d in enumerate(week["contributionDays"]):
            cx = start_x + wi * pitch
            cy = start_y + di * pitch
            col = LEVEL_COLORS.get(d["contributionLevel"], CELL_NONE)
            cnt = int(d["contributionCount"])
            if cnt > 0 and di in row_hits:
                sp, ep, ltr = row_hits[di]
                frac = (wi / max(1, n_cols - 1)) if ltr else (1.0 - wi / max(1, n_cols - 1))
                hp = sp + frac * (ep - sp)
                cls = f"pc{e_idx}"
                e_idx += 1
                eat_css.append(
                    f"      @keyframes k{cls} {{ 0%, {max(0.0, hp - 0.4):.2f}% {{ opacity: 1; }} "
                    f"{hp + 0.5:.2f}%, 95% {{ opacity: 0.14; }} 99%, 100% {{ opacity: 1; }} }}"
                    f" .{cls} {{ animation: k{cls} 14s linear infinite; }}"
                )
                cell_rects.append(
                    f'  <rect x="{cx:.1f}" y="{cy:.1f}" width="{cell}" height="{cell}" rx="4" fill="{col}" class="pellet {cls}"/>'
                )
            elif cnt > 0:
                cell_rects.append(
                    f'  <rect x="{cx:.1f}" y="{cy:.1f}" width="{cell}" height="{cell}" rx="4" fill="{col}"/>'
                )
            else:
                # Minimal pellet dot for empty slots
                dot_x = cx + cell / 2 - 1.2
                dot_y = cy + cell / 2 - 1.2
                cell_rects.append(
                    f'  <rect x="{dot_x:.1f}" y="{dot_y:.1f}" width="2.4" height="2.4" rx="1.2" fill="#1B253B"/>'
                )

    body = f"""  <defs>
    <style>
      .chomper-wrap {{ animation: chompSweep 14s linear infinite; }}
      .ghost-wrap {{ animation: chompSweep 14s linear -1.1s infinite; }}
      .jaw-top {{ animation: jawUp 0.34s ease-in-out infinite alternate; transform-origin: 0px 0px; }}
      .jaw-bot {{ animation: jawDn 0.34s ease-in-out infinite alternate; transform-origin: 0px 0px; }}
      @keyframes jawUp {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(-28deg); }} }}
      @keyframes jawDn {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(28deg); }} }}
      @keyframes chompSweep {{
{chr(10).join(kf_lines)}
      }}
{chr(10).join(eat_css)}
      @media (prefers-reduced-motion: reduce) {{
        .chomper-wrap, .ghost-wrap {{ display: none; }}
        .pellet {{ animation: none !important; opacity: 1 !important; }}
      }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="859" height="217" rx="14" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>

  <!-- HUD Header -->
  <circle cx="30" cy="30" r="3.5" fill="{SKY}"/>
  <text x="42" y="34" fill="{WHITE}" font-family="{FONT_SANS}" font-size="13.5" font-weight="700">Contribution Chomper</text>
  <text x="206" y="34" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">BEST DAY: {m["best_day"]["count"]} · LONGEST STREAK: {m["longest_streak"]}D</text>
  <text x="836" y="34" fill="{ICE}" font-family="{FONT_MONO}" font-size="10" text-anchor="end">SAPPHIRE EDITION</text>

  <!-- Inner grid arena -->
  <rect x="20" y="54" width="820" height="128" rx="10" fill="{BG}" stroke="{BORDER}" stroke-width="1"/>
{chr(10).join(cell_rects)}

  <!-- Translucent chasing ice-blue ghost -->
  <g class="ghost-wrap">
    <path d="M -5.5,5 L -5.5,-1 A 5.5,5.5 0 0 1 5.5,-1 L 5.5,5 L 3.3,3.2 L 1.2,5 L -1.2,3.2 L -3.3,5 Z" fill="{SKY}" fill-opacity="0.72"/>
    <circle cx="-2" cy="-1.2" r="1.2" fill="{BG}"/>
    <circle cx="2" cy="-1.2" r="1.2" fill="{BG}"/>
  </g>

  <!-- Animated Sapphire Pac-Chomper -->
  <g class="chomper-wrap">
    <path d="M 0,0 L 7,0 A 7,7 0 1 0 -7,0 Z" fill="{ICE}" class="jaw-top"/>
    <path d="M 0,0 L -7,0 A 7,7 0 1 0 7,0 Z" fill="{ICE}" class="jaw-bot"/>
    <circle cx="1.2" cy="-3.4" r="1.1" fill="{BG}"/>
  </g>

  <!-- Footer legend -->
  <text x="24" y="201" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9.5">CUSTOM VECTOR CHOMPER · ZERO THIRD-PARTY DEPENDENCIES</text>
  <text x="836" y="201" fill="{SKY}" font-family="{FONT_MONO}" font-size="9.5" text-anchor="end">AUTO-UPDATED EVERY 12H</text>"""
    return _svg_wrap(
        860,
        218,
        "NoxSans24 Self-Made Contribution Chomper Arcade",
        body,
    )


# =========================================================================
# 5. RECENT SHIPPED WORK (860x188) - Live Public Repositories
# =========================================================================

def _clean_text(text: str, max_len: int = 44) -> str:
    clean = " ".join(text.replace("\u2014", "-").split())
    if len(clean) > max_len:
        return clean[: max_len - 3].rstrip() + "..."
    return clean


def build_recent_work(m: dict[str, Any]) -> str:
    items = m.get("recent_repos", [])[:4]
    row_svg = []
    for idx, repo in enumerate(items):
        y = 54 + idx * 32
        sep = (
            f'  <line x1="24" y1="{y - 5}" x2="836" y2="{y - 5}" stroke="{BORDER}" stroke-width="0.8"/>\n'
            if idx > 0
            else ""
        )
        name = _clean_text(repo["name"], 24)
        lang = _clean_text(repo["lang"], 12)
        lang_w = max(46, len(lang) * 6.5 + 14)
        headline = _clean_text(repo["headline"], 44)
        meta = f'{repo["commits"]} commits · {repo["updated"]}'
        row_svg.append(
            f"{sep}"
            f'  <circle cx="30" cy="{y + 11}" r="2.8" fill="{ICE if idx == 0 else BLUE}"/>\n'
            f'  <text x="42" y="{y + 15}" fill="{WHITE}" font-family="{FONT_SANS}" font-size="12.5" font-weight="600">{escape(name)}</text>\n'
            f'  <rect x="228" y="{y + 1}" width="{lang_w:.1f}" height="19" rx="5" fill="{CARD}" stroke="{BORDER_HI}" stroke-width="0.8"/>\n'
            f'  <text x="{228 + lang_w / 2:.1f}" y="{y + 14}" fill="{SKY}" font-family="{FONT_MONO}" font-size="9.5" text-anchor="middle">{escape(lang)}</text>\n'
            f'  <text x="328" y="{y + 15}" fill="{SILVER}" font-family="{FONT_SANS}" font-size="11.5">{escape(headline)}</text>\n'
            f'  <text x="836" y="{y + 15}" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10" text-anchor="end">{escape(meta)}</text>'
        )

    body = f"""  <defs>
    <style>
      .rw-pulse {{ animation: rwBlink 2.8s ease-in-out infinite; }}
      @keyframes rwBlink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @media (prefers-reduced-motion: reduce) {{ .rw-pulse {{ animation: none; }} }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="859" height="187" rx="14" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>
  <circle cx="30" cy="30" r="3" fill="{ICE}" class="rw-pulse"/>
  <text x="41" y="34" fill="{ICE}" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.4">RECENT SHIPPED WORK</text>
  <text x="836" y="34" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10" text-anchor="end">PUBLIC REPOSITORIES · AUTO-SYNCED</text>
  <line x1="24" y1="44" x2="836" y2="44" stroke="{BORDER}" stroke-width="1"/>
{chr(10).join(row_svg)}"""
    return _svg_wrap(860, 188, "NoxSans24 Recent Shipped GitHub Repositories", body)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate live GitHub stats and arcade SVGs.")
    parser.add_argument("--username", default="NoxSans24", help="GitHub username")
    parser.add_argument("--input", type=Path, default=None, help="Optional cached GraphQL JSON file")
    args = parser.parse_args()

    raw = json.loads(args.input.read_text(encoding="utf-8")) if args.input else fetch_github_data(args.username)
    metrics = parse_metrics(raw)

    OUT.mkdir(parents=True, exist_ok=True)
    outputs = [
        ("stats-overview.svg", build_stats_overview(metrics)),
        ("stats-languages.svg", build_stats_languages(metrics)),
        ("recent-work.svg", build_recent_work(metrics)),
        ("arcade-snake.svg", build_arcade_snake(metrics)),
        ("arcade-chomper.svg", build_arcade_chomper(metrics)),
    ]
    for name, content in outputs:
        target = OUT / name
        target.write_text(content, encoding="utf-8")
        print(f"Generated {target.relative_to(ROOT).as_posix()} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
