"""Generate custom futuristic 3D animated SVG assets for prashantkumardeveloper's GitHub profile.

Pure SVG + CSS keyframe animations (no JavaScript, no foreignObject, no external fonts).
All graphics are tuned for GitHub Dark Mode (#0d1117 / #060913) with neon cyan, blue, and purple accents.
"""

from __future__ import annotations

import html
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
PROJECTS_DIR = ASSETS / "projects"

# Cohesive palette
BG_DEEP = "#060913"
BG_PANEL = "#0b1120"
BORDER = "#1e293b"
CYAN = "#00f0ff"
BLUE = "#3b82f6"
PURPLE = "#a855f7"
INDIGO = "#6366f1"
TEXT_PRIMARY = "#f8fafc"
TEXT_SECONDARY = "#94a3b8"
TEXT_MUTED = "#64748b"

SANS = "Segoe UI, Inter, -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif"
MONO = "JetBrains Mono, Cascadia Code, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def iso_point(cx: float, cy: float, x: float, y: float, z: float, scale: float = 1.0) -> tuple[float, float]:
    """Project 3D point (x, y, z) to 2D isometric coordinates."""
    cos30 = math.cos(math.radians(30))
    sin30 = math.sin(math.radians(30))
    px = cx + (x - y) * cos30 * scale
    py = cy + (x + y) * sin30 * scale - z * scale
    return round(px, 2), round(py, 2)


def iso_box(
    cx: float,
    cy: float,
    x: float,
    y: float,
    z: float,
    w: float,
    d: float,
    h: float,
    top_fill: str,
    left_fill: str,
    right_fill: str,
    stroke: str = "none",
    stroke_w: float = 0.8,
    scale: float = 1.0,
    opacity: float = 1.0,
) -> str:
    """Render an isometric 3D box (top, left, right faces)."""
    def pt(dx: float, dy: float, dz: float) -> str:
        px, py = iso_point(cx, cy, x + dx, y + dy, z + dz, scale)
        return f"{px},{py}"

    top = f"{pt(0,0,h)} {pt(w,0,h)} {pt(w,d,h)} {pt(0,d,h)}"
    left = f"{pt(0,d,0)} {pt(w,d,0)} {pt(w,d,h)} {pt(0,d,h)}"
    right = f"{pt(w,0,0)} {pt(w,d,0)} {pt(w,d,h)} {pt(w,0,h)}"
    op = f' opacity="{opacity}"' if opacity < 1.0 else ""
    sw = f' stroke="{stroke}" stroke-width="{stroke_w}" stroke-linejoin="round"' if stroke != "none" else ""
    return (
        f'<g{op}>'
        f'<polygon points="{left}" fill="{left_fill}"{sw}/>'
        f'<polygon points="{right}" fill="{right_fill}"{sw}/>'
        f'<polygon points="{top}" fill="{top_fill}"{sw}/>'
        f'</g>'
    )


def iso_wire_cube(cx: float, cy: float, size: float, stroke: str, stroke_w: float = 1.2, opacity: float = 0.8) -> str:
    """Render an isometric wireframe cube centered vertically around (cx, cy)."""
    s = size / 2
    pts = [
        iso_point(cx, cy, -s, -s, -s),
        iso_point(cx, cy, s, -s, -s),
        iso_point(cx, cy, s, s, -s),
        iso_point(cx, cy, -s, s, -s),
        iso_point(cx, cy, -s, -s, s),
        iso_point(cx, cy, s, -s, s),
        iso_point(cx, cy, s, s, s),
        iso_point(cx, cy, -s, s, s),
    ]
    edges = [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (4, 5), (5, 6), (6, 7), (7, 4),
        (0, 4), (1, 5), (2, 6), (3, 7),
    ]
    lines = "".join(
        f'<line x1="{pts[a][0]}" y1="{pts[a][1]}" x2="{pts[b][0]}" y2="{pts[b][1]}" '
        f'stroke="{stroke}" stroke-width="{stroke_w}" opacity="{opacity}"/>'
        for a, b in edges
    )
    return lines


def generate_hero_banner() -> str:
    """1200x360 animated futuristic 3D isometric hero banner."""
    # Perspective 3D horizon grid
    vp_x, vp_y = 820, 175
    grid_lines = []
    # Converging radial lines to bottom edge
    for i in range(-10, 15):
        bx = vp_x + i * 115
        grid_lines.append(
            f'<line x1="{vp_x}" y1="{vp_y}" x2="{bx}" y2="365" stroke="{BLUE}" stroke-opacity="0.16" stroke-width="1"/>'
        )
    # Horizontal perspective lines with easing
    for j in range(1, 9):
        t = (j / 8) ** 2.1
        y = vp_y + t * (365 - vp_y)
        op = 0.08 + 0.16 * (j / 8)
        grid_lines.append(
            f'<line x1="0" y1="{y:.1f}" x2="1200" y2="{y:.1f}" stroke="{CYAN}" stroke-opacity="{op:.2f}" stroke-width="1"/>'
        )

    # Floating 3D isometric pillar cluster on the right (echoes a 3D contribution city!)
    cx, cy = 945, 228
    pillars = [
        # (x, y, height, palette_key, anim_class)
        (-95, -55, 42, "blue", "p1"),
        (-52, -72, 76, "purple", "p2"),
        (-8, -50, 110, "cyan", "p3"),
        (36, -68, 62, "indigo", "p4"),
        (-62, -16, 88, "cyan", "p5"),
        (-16, -8, 138, "core", "p6"),
        (30, -20, 96, "purple", "p2"),
        (72, -32, 54, "blue", "p4"),
        (-28, 34, 60, "indigo", "p1"),
        (18, 28, 82, "cyan", "p3"),
        (60, 16, 40, "purple", "p5"),
    ]
    palettes = {
        "cyan": ("#67e8f9", "#0891b2", "#0e7490", "#00f0ff"),
        "blue": ("#60a5fa", "#1d4ed8", "#1e3a8a", "#3b82f6"),
        "purple": ("#d8b4fe", "#7e22ce", "#581c87", "#a855f7"),
        "indigo": ("#a5b4fc", "#4338ca", "#312e81", "#6366f1"),
        "core": ("#a5f3fc", "#2563eb", "#7e22ce", "#00f0ff"),
    }
    # Sort back-to-front by x+y for clean painter's algorithm
    pillars.sort(key=lambda item: item[0] + item[1])
    pillar_svg = []
    for x, y, h, key, cls in pillars:
        top, left, right, edge = palettes[key]
        pillar_svg.append(
            f'<g class="{cls}">'
            + iso_box(cx, cy, x, y, 0, 26, 26, h, top, left, right, stroke=edge, stroke_w=0.65, opacity=0.92)
            + "</g>"
        )

    # Subtle glowing stars / data particles
    particles = [
        (80, 56, 1.6, CYAN, "tw1"), (190, 38, 1.2, PURPLE, "tw2"), (330, 62, 1.5, BLUE, "tw3"),
        (465, 34, 1.3, CYAN, "tw2"), (590, 68, 1.8, PURPLE, "tw1"), (705, 42, 1.4, CYAN, "tw3"),
        (780, 118, 1.5, BLUE, "tw1"), (1110, 58, 1.7, CYAN, "tw2"), (1145, 130, 1.3, PURPLE, "tw3"),
        (1065, 92, 1.2, BLUE, "tw1"), (640, 138, 1.2, CYAN, "tw2"), (130, 305, 1.5, PURPLE, "tw3"),
        (420, 318, 1.4, CYAN, "tw1"), (660, 290, 1.3, BLUE, "tw2"), (1095, 295, 1.6, CYAN, "tw1"),
    ]
    star_svg = "".join(
        f'<circle cx="{px}" cy="{py}" r="{r}" fill="{col}" class="{cls}"/>'
        for px, py, r, col, cls in particles
    )

    # Outer rotating wireframe cube frame floating above the cluster
    outer_wire = iso_wire_cube(945, 146, 138, CYAN, stroke_w=1.0, opacity=0.35)
    inner_wire = iso_wire_cube(945, 146, 86, PURPLE, stroke_w=0.9, opacity=0.45)

    return f'''<svg width="1200" height="360" viewBox="0 0 1200 360" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Prashant Kumar — Aspiring Software Engineer | Full-Stack Developer | AI/ML Enthusiast">
  <title>Prashant Kumar — Aspiring Software Engineer | Full-Stack Developer | AI/ML Enthusiast</title>
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1200" y2="360" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#050811"/>
      <stop offset="48%" stop-color="#090f20"/>
      <stop offset="100%" stop-color="#0e0b22"/>
    </linearGradient>
    <radialGradient id="glowCyan" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(940 165) rotate(90) scale(210 290)">
      <stop offset="0%" stop-color="#00f0ff" stop-opacity="0.22"/>
      <stop offset="45%" stop-color="#3b82f6" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="#050811" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowPurple" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(180 60) rotate(90) scale(190 360)">
      <stop offset="0%" stop-color="#a855f7" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#050811" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="nameGrad" x1="0" y1="0" x2="540" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#f8fafc"/>
      <stop offset="52%" stop-color="#67e8f9"/>
      <stop offset="100%" stop-color="#c084fc"/>
    </linearGradient>
    <linearGradient id="accentBar" x1="0" y1="0" x2="1200" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#00f0ff" stop-opacity="0"/>
      <stop offset="25%" stop-color="#00f0ff" stop-opacity="0.9"/>
      <stop offset="55%" stop-color="#3b82f6" stop-opacity="0.95"/>
      <stop offset="80%" stop-color="#a855f7" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#a855f7" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="scanGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#00f0ff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#00f0ff" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#00f0ff" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="ringGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#00f0ff"/>
      <stop offset="50%" stop-color="#3b82f6"/>
      <stop offset="100%" stop-color="#a855f7"/>
    </linearGradient>
    <filter id="softGlow" x="-25%" y="-25%" width="150%" height="150%">
      <feGaussianBlur stdDeviation="5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="pillGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="2.5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <clipPath id="cardClip">
      <rect x="1" y="1" width="1198" height="358" rx="18"/>
    </clipPath>
  </defs>

  <style>
    .float-slow {{ animation: floatY 6.5s ease-in-out infinite; }}
    .float-rev {{ animation: floatRev 7.5s ease-in-out infinite; }}
    .p1 {{ animation: rise 4.4s ease-in-out infinite; }}
    .p2 {{ animation: rise 5.2s ease-in-out 0.4s infinite; }}
    .p3 {{ animation: rise 4.8s ease-in-out 0.8s infinite; }}
    .p4 {{ animation: rise 5.6s ease-in-out 1.1s infinite; }}
    .p5 {{ animation: rise 4.6s ease-in-out 0.2s infinite; }}
    .p6 {{ animation: rise 4.0s ease-in-out 0.6s infinite; }}
    .pulse {{ animation: pulseOp 2.4s ease-in-out infinite; }}
    .tw1 {{ animation: twinkle 3.6s ease-in-out infinite; }}
    .tw2 {{ animation: twinkle 4.4s ease-in-out 0.9s infinite; }}
    .tw3 {{ animation: twinkle 3.9s ease-in-out 1.6s infinite; }}
    .scan {{ animation: scanMove 6.5s linear infinite; }}
    .dash-flow {{ stroke-dasharray: 12 10; animation: dashMove 18s linear infinite; }}
    @keyframes floatY {{
      0%, 100% {{ transform: translateY(0px); }}
      50% {{ transform: translateY(-9px); }}
    }}
    @keyframes floatRev {{
      0%, 100% {{ transform: translateY(0px); }}
      50% {{ transform: translateY(7px); }}
    }}
    @keyframes rise {{
      0%, 100% {{ transform: translateY(0px); }}
      50% {{ transform: translateY(-7px); }}
    }}
    @keyframes pulseOp {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    @keyframes twinkle {{
      0%, 100% {{ opacity: 0.25; }}
      50% {{ opacity: 0.95; }}
    }}
    @keyframes scanMove {{
      0% {{ transform: translateY(-80px); }}
      100% {{ transform: translateY(420px); }}
    }}
    @keyframes dashMove {{
      0% {{ stroke-dashoffset: 0; }}
      100% {{ stroke-dashoffset: -220; }}
    }}
  </style>

  <g clip-path="url(#cardClip)">
    <!-- Background -->
    <rect x="0" y="0" width="1200" height="360" fill="url(#bgGrad)"/>
    <rect x="0" y="0" width="1200" height="360" fill="url(#glowCyan)"/>
    <rect x="0" y="0" width="1200" height="360" fill="url(#glowPurple)"/>

    <!-- Subtle top dot matrix -->
    <g opacity="0.22">
      <line x1="0" y1="60" x2="1200" y2="60" stroke="#1e293b" stroke-width="0.7" stroke-dasharray="3 12"/>
      <line x1="0" y1="120" x2="1200" y2="120" stroke="#1e293b" stroke-width="0.7" stroke-dasharray="3 12"/>
    </g>

    <!-- 3D Perspective Floor Grid -->
    <g>{''.join(grid_lines)}</g>

    <!-- Subtle Horizon Glow Line -->
    <line x1="0" y1="175" x2="1200" y2="175" stroke="url(#accentBar)" stroke-width="1" opacity="0.28"/>

    <!-- Circuit telemetry connector traces -->
    <path d="M 64 294 L 245 294 L 270 272 L 545 272" stroke="{CYAN}" stroke-width="1" stroke-opacity="0.32" fill="none" class="dash-flow"/>
    <path d="M 64 304 L 315 304 L 335 288 L 620 288" stroke="{PURPLE}" stroke-width="1" stroke-opacity="0.28" fill="none" class="dash-flow"/>

    <!-- Stars / Particles -->
    {star_svg}

    <!-- Subtle Scanline Sweep -->
    <rect x="0" y="0" width="1200" height="58" fill="url(#scanGrad)" class="scan"/>

    <!-- RIGHT SIDE: Animated 3D Isometric Cyber City / Contribution Crystal -->
    <g>
      <!-- Base Glowing Ellipses -->
      <ellipse cx="945" cy="242" rx="185" ry="72" fill="none" stroke="url(#ringGrad)" stroke-width="1.2" opacity="0.38" class="dash-flow"/>
      <ellipse cx="945" cy="242" rx="140" ry="54" fill="none" stroke="{CYAN}" stroke-width="0.8" opacity="0.28"/>
      <ellipse cx="945" cy="246" rx="115" ry="42" fill="#00f0ff" opacity="0.06"/>

      <!-- Floating Wireframe Cube Outer -->
      <g class="float-slow">{outer_wire}</g>
      <!-- Isometric 3D Pillar Cluster -->
      <g filter="url(#softGlow)" opacity="0.35">
        <ellipse cx="945" cy="210" rx="85" ry="48" fill="#3b82f6"/>
      </g>
      <g>{''.join(pillar_svg)}</g>
      <!-- Inner Floating Wireframe -->
      <g class="float-rev">{inner_wire}</g>

      <!-- Orbiting Accent Nodes -->
      <circle cx="806" cy="182" r="4.5" fill="{CYAN}" filter="url(#pillGlow)" class="pulse"/>
      <circle cx="1084" cy="126" r="4" fill="{PURPLE}" filter="url(#pillGlow)" class="pulse"/>
      <circle cx="1072" cy="252" r="3.5" fill="{BLUE}" filter="url(#pillGlow)" class="tw1"/>
      <circle cx="826" cy="96" r="3" fill="{CYAN}" class="tw2"/>
    </g>

    <!-- LEFT SIDE: Hero Typography -->
    <!-- Status Badge Pill -->
    <g transform="translate(64, 58)">
      <rect x="0" y="0" width="332" height="28" rx="14" fill="#0d172c" stroke="#00f0ff" stroke-opacity="0.45" stroke-width="1"/>
      <circle cx="16" cy="14" r="4" fill="{CYAN}" filter="url(#pillGlow)" class="pulse"/>
      <text x="30" y="18.5" fill="#e2e8f0" font-family="{MONO}" font-size="11" letter-spacing="1.3">PRASHANTKUMARDEVELOPER · B.TECH CSE</text>
    </g>

    <!-- Main Name -->
    <text x="64" y="152" fill="url(#nameGrad)" font-family="{SANS}" font-size="56" font-weight="800" letter-spacing="-0.5">Prashant Kumar</text>

    <!-- Subtitle / Role Line -->
    <text x="64" y="191" fill="#e2e8f0" font-family="{SANS}" font-size="18" font-weight="600" letter-spacing="0.1">
      Aspiring Software Engineer <tspan fill="{CYAN}">|</tspan> Full-Stack Developer <tspan fill="{PURPLE}">|</tspan> AI/ML Enthusiast
    </text>

    <!-- Grounded One-Liner -->
    <text x="64" y="226" fill="{TEXT_SECONDARY}" font-family="{SANS}" font-size="15.5" font-weight="400">
      Building production-ready platforms with Next.js, TypeScript, FastAPI, Python &amp; Explainable AI.
    </text>

    <!-- Mini Telemetry Pills (always accurate, never go stale) -->
    <g transform="translate(64, 248)" font-family="{MONO}" font-size="11.5">
      <rect x="0" y="0" width="146" height="28" rx="6" fill="#0b1529" stroke="#1e293b"/>
      <text x="12" y="18" fill="{CYAN}">●</text>
      <text x="28" y="18" fill="{TEXT_SECONDARY}">Full-Stack &amp; AI</text>

      <rect x="158" y="0" width="166" height="28" rx="6" fill="#0b1529" stroke="#1e293b"/>
      <text x="170" y="18" fill="{PURPLE}">●</text>
      <text x="186" y="18" fill="{TEXT_SECONDARY}">RAG · ML · Security</text>

      <rect x="336" y="0" width="176" height="28" rx="6" fill="#0b1529" stroke="#1e293b"/>
      <text x="348" y="18" fill="#60a5fa">●</text>
      <text x="364" y="18" fill="{TEXT_SECONDARY}">TypeScript · Python</text>
    </g>

    <!-- Bottom HUD Footer Strip -->
    <text x="64" y="330" fill="{TEXT_MUTED}" font-family="{MONO}" font-size="10.5" letter-spacing="1.4">
      // SYSTEM.ONLINE  ·  PORTFOLIO.V2  ·  OPEN TO SWE &amp; AI ENGINEERING ROLES
    </text>

    <!-- Top & Bottom Neon Accent Lines -->
    <rect x="0" y="0" width="1200" height="2.5" fill="url(#accentBar)"/>
    <rect x="0" y="357.5" width="1200" height="2.5" fill="url(#accentBar)"/>

    <!-- Corner HUD Brackets -->
    <path d="M 18 36 L 18 18 L 36 18" stroke="{CYAN}" stroke-opacity="0.7" stroke-width="1.8" fill="none"/>
    <path d="M 1182 36 L 1182 18 L 1164 18" stroke="{PURPLE}" stroke-opacity="0.7" stroke-width="1.8" fill="none"/>
    <path d="M 18 324 L 18 342 L 36 342" stroke="{BLUE}" stroke-opacity="0.7" stroke-width="1.8" fill="none"/>
    <path d="M 1182 324 L 1182 342 L 1164 342" stroke="{CYAN}" stroke-opacity="0.7" stroke-width="1.8" fill="none"/>
  </g>

  <!-- Outer Crisp Frame Border -->
  <rect x="0.75" y="0.75" width="1198.5" height="358.5" rx="18" stroke="#1e293b" stroke-width="1.5"/>
</svg>
'''


def generate_divider() -> str:
    """1200x22 animated neon pulse laser divider."""
    return f'''<svg width="1200" height="22" viewBox="0 0 1200 22" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Section Divider">
  <defs>
    <linearGradient id="divBase" x1="0" y1="0" x2="1200" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#00f0ff" stop-opacity="0"/>
      <stop offset="20%" stop-color="#1e293b" stop-opacity="0.8"/>
      <stop offset="50%" stop-color="#3b82f6" stop-opacity="0.9"/>
      <stop offset="80%" stop-color="#1e293b" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="#a855f7" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="divBeam" x1="0" y1="0" x2="260" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#00f0ff" stop-opacity="0"/>
      <stop offset="40%" stop-color="#00f0ff" stop-opacity="1"/>
      <stop offset="70%" stop-color="#a855f7" stop-opacity="1"/>
      <stop offset="100%" stop-color="#a855f7" stop-opacity="0"/>
    </linearGradient>
    <filter id="glowD" x="-10%" y="-200%" width="120%" height="500%">
      <feGaussianBlur stdDeviation="2.5" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <style>
    .beam {{ animation: sweep 4.2s ease-in-out infinite; }}
    @keyframes sweep {{
      0% {{ transform: translateX(-280px); opacity: 0; }}
      15% {{ opacity: 1; }}
      85% {{ opacity: 1; }}
      100% {{ transform: translateX(1220px); opacity: 0; }}
    }}
  </style>
  <line x1="0" y1="11" x2="1200" y2="11" stroke="url(#divBase)" stroke-width="1.2"/>
  <g class="beam" filter="url(#glowD)">
    <rect x="0" y="9.5" width="260" height="3" rx="1.5" fill="url(#divBeam)"/>
  </g>
  <polygon points="600,5 606,11 600,17 594,11" fill="#060913" stroke="#00f0ff" stroke-width="1.2"/>
</svg>
'''


def generate_footer() -> str:
    """1200x170 animated futuristic 3D neon wave footer."""
    return f'''<svg width="1200" height="170" viewBox="0 0 1200 170" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Footer — Thanks for visiting Prashant Kumar's GitHub Profile">
  <title>Animated Futuristic Footer</title>
  <defs>
    <linearGradient id="fBg" x1="0" y1="0" x2="1200" y2="170" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#050811"/>
      <stop offset="50%" stop-color="#0a1024"/>
      <stop offset="100%" stop-color="#110b29"/>
    </linearGradient>
    <linearGradient id="waveCyan" x1="0" y1="0" x2="1200" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#00f0ff" stop-opacity="0.18"/>
      <stop offset="50%" stop-color="#3b82f6" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#a855f7" stop-opacity="0.22"/>
    </linearGradient>
    <linearGradient id="wavePurple" x1="0" y1="0" x2="1200" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#a855f7" stop-opacity="0.26"/>
      <stop offset="50%" stop-color="#00f0ff" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="#3b82f6" stop-opacity="0.30"/>
    </linearGradient>
    <linearGradient id="topNeon" x1="0" y1="0" x2="1200" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#00f0ff" stop-opacity="0"/>
      <stop offset="30%" stop-color="#00f0ff" stop-opacity="0.85"/>
      <stop offset="55%" stop-color="#3b82f6" stop-opacity="0.9"/>
      <stop offset="80%" stop-color="#a855f7" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#a855f7" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="sigGrad" x1="350" y1="0" x2="850" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#67e8f9"/>
      <stop offset="50%" stop-color="#f8fafc"/>
      <stop offset="100%" stop-color="#c084fc"/>
    </linearGradient>
    <clipPath id="footClip">
      <rect x="0" y="0" width="1200" height="170" rx="16"/>
    </clipPath>
  </defs>
  <style>
    .w1 {{ animation: waveDrift1 9s ease-in-out infinite; }}
    .w2 {{ animation: waveDrift2 11s ease-in-out infinite; }}
    .dot {{ animation: dotPulse 2.6s ease-in-out infinite; }}
    @keyframes waveDrift1 {{
      0%, 100% {{ transform: translateX(0px) translateY(0px); }}
      50% {{ transform: translateX(-36px) translateY(-5px); }}
    }}
    @keyframes waveDrift2 {{
      0%, 100% {{ transform: translateX(0px) translateY(0px); }}
      50% {{ transform: translateX(30px) translateY(4px); }}
    }}
    @keyframes dotPulse {{
      0%, 100% {{ opacity: 0.95; }}
      50% {{ opacity: 0.35; }}
    }}
  </style>
  <g clip-path="url(#footClip)">
    <rect width="1200" height="170" fill="url(#fBg)"/>

    <!-- Layered Animated Waves -->
    <g class="w1">
      <path d="M -80 112 C 120 72, 260 148, 460 104 C 660 60, 820 140, 1020 96 C 1140 70, 1220 110, 1320 92 L 1320 185 L -80 185 Z" fill="url(#waveCyan)"/>
      <path d="M -80 112 C 120 72, 260 148, 460 104 C 660 60, 820 140, 1020 96 C 1140 70, 1220 110, 1320 92" stroke="#00f0ff" stroke-opacity="0.45" stroke-width="1.2" fill="none"/>
    </g>
    <g class="w2">
      <path d="M -80 128 C 160 160, 320 86, 560 124 C 780 158, 940 84, 1180 122 C 1240 132, 1290 120, 1320 116 L 1320 185 L -80 185 Z" fill="url(#wavePurple)"/>
      <path d="M -80 128 C 160 160, 320 86, 560 124 C 780 158, 940 84, 1180 122 C 1240 132, 1290 120, 1320 116" stroke="#a855f7" stroke-opacity="0.45" stroke-width="1.2" fill="none"/>
    </g>

    <!-- Center Typography -->
    <text x="600" y="54" text-anchor="middle" fill="url(#sigGrad)" font-family="{SANS}" font-size="22" font-weight="700" letter-spacing="0.4">
      Thanks for stopping by. Let&#39;s build something impactful.
    </text>
    <text x="600" y="82" text-anchor="middle" fill="{TEXT_SECONDARY}" font-family="{MONO}" font-size="12" letter-spacing="1.2">
      <tspan fill="{CYAN}" class="dot">●</tspan>  PRASHANT KUMAR  ·  GITHUB.COM/PRASHANTKUMARDEVELOPER  ·  OPEN TO COLLABORATION
    </text>

    <!-- Bottom signature -->
    <text x="600" y="148" text-anchor="middle" fill="#cbd5e1" font-family="{MONO}" font-size="10.5" letter-spacing="1.6" opacity="0.72">
      DESIGNED WITH SVG + CSS KEYFRAMES  ·  AUTO-UPDATED VIA GITHUB ACTIONS
    </text>

    <!-- Accent Border -->
    <rect x="0" y="0" width="1200" height="2" fill="url(#topNeon)"/>
  </g>
  <rect x="0.75" y="0.75" width="1198.5" height="168.5" rx="16" stroke="#1e293b" stroke-width="1.2"/>
</svg>
'''


def _iso_glyph(kind: str, accent: str, accent2: str) -> str:
    """Unique mini 3D isometric emblem per project card, centered around (468, 66)."""
    cx, cy = 472, 66
    if kind == "mic":  # MockMate AI
        return (
            iso_box(cx, cy, -16, -16, -14, 32, 32, 10, "#1e293b", "#0f172a", "#172554", accent, 0.9)
            + iso_box(cx, cy, -9, -9, -4, 18, 18, 28, accent, accent2, "#1d4ed8", "#e0f2fe", 0.6)
            + f'<circle cx="{cx}" cy="{cy - 36}" r="4.5" fill="{accent}" class="pulse"/>'
        )
    if kind == "stairs":  # Placement Prep Hub
        return (
            iso_box(cx, cy, -22, 2, -16, 16, 16, 14, "#60a5fa", "#1d4ed8", "#1e3a8a", accent, 0.7)
            + iso_box(cx, cy, -4, -6, -16, 16, 16, 26, "#c084fc", "#7e22ce", "#581c87", accent2, 0.7)
            + iso_box(cx, cy, 12, -16, -16, 16, 16, 40, accent, "#0891b2", "#0e7490", "#e0f2fe", 0.7)
        )
    if kind == "shop":  # ShopSphere
        return (
            iso_box(cx, cy, -18, -14, -14, 36, 28, 24, "#1e293b", "#172554", "#0f172a", accent, 0.85)
            + iso_box(cx, cy, -10, -8, 10, 20, 16, 16, accent, accent2, "#0369a1", "#e0f2fe", 0.6)
        )
    if kind == "docs":  # DocuChat RAG
        return (
            iso_box(cx, cy, -18, -12, -16, 32, 24, 7, "#1e293b", "#0f172a", "#1e1b4b", accent2, 0.8)
            + iso_box(cx, cy, -14, -10, -5, 32, 24, 7, "#3b82f6", "#1d4ed8", "#1e3a8a", accent, 0.8)
            + iso_box(cx, cy, -10, -8, 6, 32, 24, 7, accent, "#0891b2", "#0e7490", "#ecfeff", 0.75)
        )
    if kind == "radar":  # ScamRadar
        return (
            f'<ellipse cx="{cx}" cy="{cy + 4}" rx="34" ry="18" fill="none" stroke="{accent}" stroke-opacity="0.45" stroke-width="1"/>'
            f'<ellipse cx="{cx}" cy="{cy + 4}" rx="20" ry="10.5" fill="none" stroke="{accent2}" stroke-opacity="0.6" stroke-width="1"/>'
            + iso_box(cx, cy, -9, -9, -10, 18, 18, 24, accent, "#7e22ce", "#0e7490", "#e0f2fe", 0.75)
            + f'<circle cx="{cx + 22}" cy="{cy - 4}" r="3.5" fill="{accent}" class="pulse"/>'
        )
    if kind == "tax":  # TaxSaathi
        return (
            iso_box(cx, cy, -20, -14, -14, 18, 18, 22, "#60a5fa", "#1d4ed8", "#1e3a8a", accent, 0.75)
            + iso_box(cx, cy, 0, -14, -14, 18, 18, 34, accent, "#0891b2", "#0e7490", "#e0f2fe", 0.75)
            + iso_box(cx, cy, -10, 6, -14, 18, 14, 12, "#c084fc", "#7e22ce", "#581c87", accent2, 0.7)
        )
    if kind == "shield":  # Provisio IAM
        return (
            iso_wire_cube(cx, cy - 2, 46, accent2, stroke_w=1.0, opacity=0.55)
            + iso_box(cx, cy, -12, -12, -12, 24, 24, 24, accent, accent2, "#1e3a8a", "#e0f2fe", 0.75)
        )
    # LedgerGuard AML
    return (
        iso_box(cx, cy, -22, -4, -12, 16, 16, 16, accent, "#0891b2", "#0e7490", "#e0f2fe", 0.7)
        + iso_box(cx, cy, 6, -4, -12, 16, 16, 16, "#c084fc", "#7e22ce", "#581c87", accent2, 0.7)
        + iso_box(cx, cy, -8, -18, 4, 16, 16, 18, "#60a5fa", "#2563eb", "#1e3a8a", accent, 0.75)
    )


def generate_project_card(project: dict) -> str:
    """540x218 glassmorphic futuristic 3D SVG card for a featured project."""
    pid = project["id"]
    accent = project["accent"]
    accent2 = project["accent2"]
    title = esc(project["title"])
    category = esc(project["category"])
    desc1 = esc(project["desc1"])
    desc2 = esc(project["desc2"])
    meta_left = esc(project["meta_left"])
    meta_right = esc(project["meta_right"])
    tags = project["tags"]

    tag_svg = []
    tx = 24
    for tag in tags:
        tw = max(48, len(tag) * 6.8 + 18)
        tag_svg.append(
            f'<rect x="{tx}" y="138" width="{tw:.0f}" height="22" rx="5" fill="#0f172a" stroke="{accent}" stroke-opacity="0.32" stroke-width="0.9"/>'
            f'<text x="{tx + tw / 2:.1f}" y="152.5" text-anchor="middle" fill="#cbd5e1" font-family="{MONO}" font-size="10.2">{esc(tag)}</text>'
        )
        tx += tw + 8

    glyph = _iso_glyph(project["glyph"], accent, accent2)

    return f'''<svg width="540" height="218" viewBox="0 0 540 218" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{title} — {category}">
  <title>{title}</title>
  <defs>
    <linearGradient id="bg-{pid}" x1="0" y1="0" x2="540" y2="218" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#080d1a"/>
      <stop offset="100%" stop-color="#0d1326"/>
    </linearGradient>
    <radialGradient id="orb-{pid}" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(472 68) rotate(90) scale(95 110)">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.24"/>
      <stop offset="55%" stop-color="{accent2}" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#080d1a" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="top-{pid}" x1="0" y1="0" x2="540" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="55%" stop-color="{accent2}" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="{accent2}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="clip-{pid}">
      <rect x="0" y="0" width="540" height="218" rx="14"/>
    </clipPath>
  </defs>
  <style>
    .float-{pid} {{ animation: floatCard 5.6s ease-in-out infinite; }}
    .pulse {{ animation: pDot 2.4s ease-in-out infinite; }}
    @keyframes floatCard {{
      0%, 100% {{ transform: translateY(0px); }}
      50% {{ transform: translateY(-4px); }}
    }}
    @keyframes pDot {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
  </style>
  <g clip-path="url(#clip-{pid})">
    <rect width="540" height="218" fill="url(#bg-{pid})"/>
    <rect width="540" height="218" fill="url(#orb-{pid})"/>
    <rect x="0" y="0" width="540" height="2.6" fill="url(#top-{pid})"/>

    <!-- Subtle grid hint top right -->
    <g opacity="0.14" stroke="{accent}" stroke-width="0.6">
      <line x1="395" y1="0" x2="395" y2="128"/>
      <line x1="435" y1="0" x2="435" y2="128"/>
      <line x1="475" y1="0" x2="475" y2="128"/>
      <line x1="515" y1="0" x2="515" y2="128"/>
      <line x1="380" y1="42" x2="540" y2="42"/>
      <line x1="380" y1="84" x2="540" y2="84"/>
    </g>

    <!-- 3D Isometric Emblem -->
    <g class="float-{pid}">{glyph}</g>

    <!-- Category Eyebrow -->
    <circle cx="29" cy="30" r="3.5" fill="{accent}" class="pulse"/>
    <text x="40" y="34" fill="{accent}" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="1.2">{category}</text>

    <!-- Title -->
    <text x="24" y="68" fill="{TEXT_PRIMARY}" font-family="{SANS}" font-size="22.5" font-weight="700">{title}</text>

    <!-- 2-line Description -->
    <text x="24" y="96" fill="{TEXT_SECONDARY}" font-family="{SANS}" font-size="13.2">{desc1}</text>
    <text x="24" y="116" fill="{TEXT_SECONDARY}" font-family="{SANS}" font-size="13.2">{desc2}</text>

    <!-- Tech Stack Pills -->
    {''.join(tag_svg)}

    <!-- Bottom Divider & Meta -->
    <line x1="24" y1="176" x2="516" y2="176" stroke="#1e293b" stroke-width="1"/>
    <text x="24" y="198" fill="{TEXT_MUTED}" font-family="{MONO}" font-size="11">{meta_left}</text>
    <text x="516" y="198" text-anchor="end" fill="{accent}" font-family="{MONO}" font-size="11" font-weight="600">{meta_right}</text>
  </g>
  <rect x="0.75" y="0.75" width="538.5" height="216.5" rx="14" stroke="#1e293b" stroke-width="1.3"/>
</svg>
'''


PROJECTS = [
    {
        "id": "mockmate",
        "filename": "mockmate.svg",
        "title": "MockMate AI",
        "category": "AI INTERVIEWS · FULL-STACK",
        "desc1": "AI mock interview platform with PDF resume parsing,",
        "desc2": "voice & text interviews, evaluation, and analytics.",
        "tags": ["Next.js", "TypeScript", "MongoDB", "Gemini AI"],
        "meta_left": "TypeScript · ★ 1 · Live on Vercel",
        "meta_right": "View Repo →",
        "accent": "#00f0ff",
        "accent2": "#3b82f6",
        "glyph": "mic",
    },
    {
        "id": "placement-hub",
        "filename": "placement-hub.svg",
        "title": "Placement Preparation Hub",
        "category": "EDTECH · MERN PLATFORM",
        "desc1": "Campus placement platform for DSA, Aptitude, CS core,",
        "desc2": "company-wise questions, tracking, and admin tools.",
        "tags": ["React", "Node.js", "Express", "MongoDB"],
        "meta_left": "JavaScript · ★ 1 · Full-Stack MERN",
        "meta_right": "View Repo →",
        "accent": "#a855f7",
        "accent2": "#3b82f6",
        "glyph": "stairs",
    },
    {
        "id": "shopsphere",
        "filename": "shopsphere.svg",
        "title": "ShopSphere",
        "category": "E-COMMERCE · MULTI-ROLE",
        "desc1": "Multi-role marketplace engineered with PHP (PDO),",
        "desc2": "MySQL, and separated admin, seller, staff & user flows.",
        "tags": ["PHP 8+", "MySQL", "JavaScript", "HTML/CSS"],
        "meta_left": "ecommerce-website · PHP · Full-Stack",
        "meta_right": "View Repo →",
        "accent": "#3b82f6",
        "accent2": "#00f0ff",
        "glyph": "shop",
    },
    {
        "id": "docuchat",
        "filename": "docuchat.svg",
        "title": "DocuChat",
        "category": "RAG · VECTOR SEARCH",
        "desc1": "AI RAG platform to chat with PDFs using semantic",
        "desc2": "vector embeddings and verifiable page-level citations.",
        "tags": ["Next.js 16", "LangChain", "Gemini AI", "Atlas"],
        "meta_left": "TypeScript · Document Intelligence",
        "meta_right": "View Repo →",
        "accent": "#00f0ff",
        "accent2": "#a855f7",
        "glyph": "docs",
    },
    {
        "id": "scamradar",
        "filename": "scamradar.svg",
        "title": "ScamRadar",
        "category": "CYBERSECURITY · MULTILINGUAL ML",
        "desc1": "AI scam detector screening SMS, WhatsApp, phishing",
        "desc2": "URLs, UPI requests, QR codes & suspicious screenshots.",
        "tags": ["Next.js 15", "FastAPI", "PostgreSQL", "Scikit-learn"],
        "meta_left": "TypeScript · Python · ★ 1 · Docker",
        "meta_right": "View Repo →",
        "accent": "#a855f7",
        "accent2": "#00f0ff",
        "glyph": "radar",
    },
    {
        "id": "taxsaathi",
        "filename": "taxsaathi.svg",
        "title": "TaxSaathi",
        "category": "FINTECH · TAX ENGINE",
        "desc1": "FY 2026-27 Indian tax planner pairing AI document",
        "desc2": "extraction with a 100% deterministic Python tax engine.",
        "tags": ["Next.js 15", "FastAPI", "SQLAlchemy", "OCR"],
        "meta_left": "TypeScript · Python · ★ 1",
        "meta_right": "View Repo →",
        "accent": "#3b82f6",
        "accent2": "#a855f7",
        "glyph": "tax",
    },
    {
        "id": "provisio",
        "filename": "provisio.svg",
        "title": "Provisio",
        "category": "IAM · ACCESS GOVERNANCE",
        "desc1": "Enterprise Identity Lifecycle & IGA platform with JML",
        "desc2": "workflows, SCIM 2.0, RBAC & ML anomaly detection.",
        "tags": ["Next.js 15", "Prisma", "PostgreSQL", "FastAPI"],
        "meta_left": "TypeScript · Python · ★ 1 · Docker",
        "meta_right": "View Repo →",
        "accent": "#00f0ff",
        "accent2": "#6366f1",
        "glyph": "shield",
    },
    {
        "id": "ledgerguard",
        "filename": "ledgerguard.svg",
        "title": "LedgerGuard",
        "category": "AML · EXPLAINABLE AI",
        "desc1": "AI-assisted AML transaction monitoring with LightGBM,",
        "desc2": "SHAP scoring, NetworkX entity graphs & case workflows.",
        "tags": ["Next.js 15", "FastAPI", "LightGBM", "NetworkX"],
        "meta_left": "TypeScript · Python · ★ 1 · Docker",
        "meta_right": "View Repo →",
        "accent": "#6366f1",
        "accent2": "#00f0ff",
        "glyph": "nodes",
    },
]


def main() -> None:
    PROJECTS_DIR.mkdir(parents=True, exist_ok=True)
    (ASSETS / "hero-banner.svg").write_text(generate_hero_banner(), encoding="utf-8")
    (ASSETS / "divider.svg").write_text(generate_divider(), encoding="utf-8")
    (ASSETS / "footer.svg").write_text(generate_footer(), encoding="utf-8")
    for p in PROJECTS:
        (PROJECTS_DIR / p["filename"]).write_text(generate_project_card(p), encoding="utf-8")
    print(f"Generated 3 layout SVGs + {len(PROJECTS)} project card SVGs in {ASSETS}")


if __name__ == "__main__":
    main()
