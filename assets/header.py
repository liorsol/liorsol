#!/usr/bin/env python3
"""Writes header-light.svg and header-dark.svg next to this file. Run: python3 assets/header.py"""
from pathlib import Path

THEMES = {
    "light": dict(bg="#f6f7f9", grid="#d9dde4", ink="#15171c", muted="#5b6170", legacy="#8a93a6", fintier="#a9b0bf",
                  fullstack="#d99a00", infra="#2d5be3", ai="#c2255c", data="#0f9468", cost="#e8590c", people="#0b8a8f"),
    "dark": dict(bg="#0d1117", grid="#232a35", ink="#e6e8ee", muted="#98a0b0", legacy="#6b7488", fintier="#8891a3",
                 fullstack="#f0b429", infra="#4a74f0", ai="#d63a71", data="#22b585", cost="#f2793a", people="#1fb3b8"),
}

ROLES = [  # (marker colour key, text) cycled under the name
    ("infra", "Senior Infrastructure &amp; DevOps Engineer"),
    ("fullstack", "Full-Stack Developer  ·  Node.js · TypeScript · React"),
    ("ai", "AI-assisted infrastructure  ·  Claude Code · MCP · agents"),
]

# career bar: (label, years, colour key); 53.68 px per year over 1020 px
SEGMENTS = [("IBM 2007", 9.0, "legacy"), ("FinTier", 2.33, "fintier"),
            ("Optibus · full stack", 3.2, "fullstack"), ("DevOps 2022 - 2026", 4.47, "infra")]

DOTS = [(735, 48, "data"), (812, 96, "infra"), (868, 36, "cost"), (930, 128, "ai"), (985, 70, "people"),
        (1040, 150, "fullstack"), (1092, 42, "infra"), (1138, 110, "data"), (770, 170, "ai"), (1005, 196, "cost"),
        (900, 205, "people"), (1150, 190, "fullstack"), (845, 140, "data"), (1070, 92, "ai")]


def svg(t):
    cycle = 3 * 3.2
    roles = []
    for i, (key, text) in enumerate(ROLES):
        roles.append(f'''  <g class="role r{i}">
    <rect x="60" y="141" width="12" height="12" rx="3" fill="{t[key]}"/>
    <text x="84" y="153" class="roletext" fill="{t[key]}">{text}</text>
  </g>''')
    role_css = "\n".join(f"  .r{i}{{animation-delay:{i * cycle / 3:.1f}s}}" for i in range(len(ROLES)))

    x, segs, labels = 60.0, [], []
    for i, (label, years, key) in enumerate(SEGMENTS):
        w = years * 1020 / sum(s[1] for s in SEGMENTS)
        segs.append(f'  <rect class="seg" style="animation-delay:{0.3 + i * 0.35:.2f}s" x="{x:.1f}" y="246" width="{w:.1f}" height="8" '
                    f'rx="{4 if i in (0, len(SEGMENTS) - 1) else 0}" fill="{t[key]}"/>')
        labels.append(f'  <text class="lbl" style="animation-delay:{0.5 + i * 0.35:.2f}s" x="{x:.1f}" y="278">{label}</text>')
        x += w

    dots = "\n".join(f'  <circle class="dot" style="animation-delay:{(i * 0.37) % 3:.2f}s" cx="{cx}" cy="{cy}" r="3.2" fill="{t[k]}"/>'
                     for i, (cx, cy, k) in enumerate(DOTS))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 310" width="1200" height="310" role="img" aria-labelledby="title">
<title id="title">Lior Solomon: Senior Infrastructure &amp; DevOps Engineer, Full-Stack Developer, AI-assisted infrastructure</title>
<defs>
  <pattern id="grid" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="{t['grid']}"/></pattern>
  <linearGradient id="fg"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".35" stop-color="#fff"/></linearGradient>
  <mask id="fade"><rect x="600" width="600" height="310" fill="url(#fg)"/></mask>
</defs>
<style>
  text{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}}
  .name{{font-size:58px;font-weight:800;letter-spacing:-1.5px}}
  .roletext{{font-size:23px;font-weight:600}}
  .stack,.lbl{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}}
  .stack{{font-size:16px}}
  .lbl{{font-size:13px;fill:{t['muted']};animation:fadein .6s ease backwards}}
  .role{{opacity:0;animation:role {cycle}s infinite}} .r0{{opacity:1}}
{role_css}
  @keyframes role{{0%{{opacity:0;transform:translateY(8px)}}4%,29%{{opacity:1;transform:none}}33%,100%{{opacity:0;transform:translateY(-8px)}}}}
  .seg{{transform-box:fill-box;transform-origin:left;animation:grow .7s cubic-bezier(.2,.7,.2,1) backwards}}
  @keyframes grow{{from{{transform:scaleX(0)}}}}
  @keyframes fadein{{from{{opacity:0}}}}
  .next{{stroke-dasharray:4 6;animation:march 1s linear infinite,fadein .6s 1.9s ease backwards}}
  @keyframes march{{to{{stroke-dashoffset:-10}}}}
  .ping{{transform-box:fill-box;transform-origin:center;animation:ping 2.4s 2s ease-out infinite;opacity:0}}
  @keyframes ping{{0%{{opacity:.7;transform:scale(1)}}100%{{opacity:0;transform:scale(3.2)}}}}
  .dot{{animation:twinkle 3s ease-in-out infinite}}
  @keyframes twinkle{{0%,100%{{opacity:.25}}50%{{opacity:.95}}}}
  @media (prefers-reduced-motion:reduce){{
    *{{animation:none!important}}
  }}
</style>
<rect width="1200" height="310" rx="18" fill="{t['bg']}"/>
<rect x="600" width="600" height="310" fill="url(#grid)" mask="url(#fade)"/>
<rect width="1200" height="310" rx="18" fill="none" stroke="{t['grid']}"/>
{dots}
  <text x="58" y="104" class="name" fill="{t['ink']}">Lior Solomon</text>
{chr(10).join(roles)}
  <text x="60" y="200" class="stack" fill="{t['muted']}">AWS · EKS/Kubernetes · MongoDB · CI/CD · Node.js · TypeScript</text>
{chr(10).join(segs)}
{chr(10).join(labels)}
  <line class="next" x1="1088" y1="250" x2="1128" y2="250" stroke="{t['muted']}" stroke-width="3" stroke-linecap="round"/>
  <circle cx="1136" cy="250" r="5" fill="{t['data']}" class="next"/>
  <circle cx="1136" cy="250" r="5" fill="none" stroke="{t['data']}" stroke-width="2" class="ping"/>
  <text class="lbl" style="animation-delay:2s" x="1092" y="278">next</text>
</svg>
'''


for name, theme in THEMES.items():
    (Path(__file__).parent / f"header-{name}.svg").write_text(svg(theme))
