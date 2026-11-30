"""Generate animated SVGs for the GitHub profile README.

Outputs:
  assets/banner.svg   - binary rain header with name
  assets/terminal.svg - terminal session that types itself out
"""
import os
import random
import sys
from xml.sax.saxutils import escape

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

FONT = "'JetBrains Mono','Fira Code','SF Mono',SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

# palette (GitHub dark)
BG = "#0d1117"
BORDER = "#30363d"
FG = "#c9d1d9"
DIM = "#8b949e"
GREEN = "#7ee787"
BLUE = "#79c0ff"
PURPLE = "#d2a8ff"
YELLOW = "#e3b341"
ORANGE = "#ffa657"
RED = "#ff7b72"


# ---------------------------------------------------------------- banner
def banner():
    W, H = 900, 200
    random.seed(49)
    cols = []
    step = 18
    for i, x in enumerate(range(6, W, step)):
        n = 16
        bits = [random.choice("01") for _ in range(n)]
        col_h = n * 16
        dur = random.uniform(7, 16)
        op = random.choice([0.10, 0.14, 0.18, 0.24, 0.32])
        phase = random.uniform(0, dur)
        # three stacked copies -> seamless loop, always covering the viewport
        tsp = "".join(
            f'<tspan x="{x}" dy="16">{b}</tspan>' for b in bits * 3
        )
        cols.append(
            f'<g opacity="{op}"><text y="{-col_h:.0f}" font-size="13" fill="#3fb950">{tsp}'
            f'<animateTransform attributeName="transform" type="translate" '
            f'from="0 0" to="0 {col_h}" dur="{dur:.1f}s" begin="-{phase:.1f}s" repeatCount="indefinite"/>'
            f"</text></g>"
        )
    # a few bright "head" glyphs falling faster
    heads = []
    for _ in range(9):
        x = 6 + step * random.randrange(0, W // step)
        dur = random.uniform(3, 6)
        delay = random.uniform(0, 5)
        heads.append(
            f'<text x="{x}" y="0" font-size="13" fill="#aff5b4" opacity="0.9">{random.choice("01")}'
            f'<animate attributeName="y" from="-20" to="{H + 20}" dur="{dur:.1f}s" begin="{delay:.1f}s" repeatCount="indefinite"/>'
            f"</text>"
        )

    name = "Betselot Kidane"
    sub = "software engineer  ·  agentic ai  ·  backend  ·  mobile"
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Betselot Kidane - Software Engineer">
  <title>Betselot Kidane - Software Engineer</title>
  <defs>
    <clipPath id="r"><rect width="{W}" height="{H}" rx="12"/></clipPath>
    <radialGradient id="v" cx="50%" cy="50%" r="60%">
      <stop offset="0%" stop-color="{BG}" stop-opacity="0.95"/>
      <stop offset="55%" stop-color="{BG}" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="{BG}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{BG}" stop-opacity="1"/>
      <stop offset="18%" stop-color="{BG}" stop-opacity="0"/>
      <stop offset="82%" stop-color="{BG}" stop-opacity="0"/>
      <stop offset="100%" stop-color="{BG}" stop-opacity="1"/>
    </linearGradient>
  </defs>
  <g clip-path="url(#r)" font-family="{FONT}">
    <rect width="{W}" height="{H}" fill="{BG}"/>
    {''.join(cols)}
    {''.join(heads)}
    <rect width="{W}" height="{H}" fill="url(#fade)"/>
    <ellipse cx="{W/2}" cy="{H/2}" rx="380" ry="95" fill="url(#v)"/>
    <text x="{W/2}" y="92" text-anchor="middle" font-size="42" font-weight="700" fill="#f0f6fc" letter-spacing="1">
      <tspan fill="{GREEN}">&gt;</tspan> {escape(name)}<tspan fill="{GREEN}">_<animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/></tspan>
    </text>
    <text x="{W/2}" y="132" text-anchor="middle" font-size="15" fill="{DIM}" letter-spacing="0.5">{escape(sub)}</text>
    <text x="{W/2}" y="160" text-anchor="middle" font-size="12" fill="#3fb950" opacity="0.8">// addis ababa, ethiopia</text>
  </g>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="none" stroke="{BORDER}"/>
</svg>
"""
    with open(os.path.join(OUT, "banner.svg"), "w", encoding="utf-8") as f:
        f.write(svg)


# ---------------------------------------------------------------- terminal
# A line is a list of (text, color) segments.
# kind: "cmd" lines are typed, "out" lines appear at once.
def seg(t, c=FG, bold=False):
    return (t, c, bold)


PROMPT = [seg("betselot", GREEN, True), seg("@", DIM), seg("addis", GREEN, True),
          seg(":", DIM), seg("~", BLUE, True), seg("$ ", DIM)]

SCRIPT = [
    ("cmd", "whoami"),
    ("out", [seg("Betselot Kidane", "#f0f6fc", True), seg("  -  Software Engineer from Addis Ababa, Ethiopia", FG)]),
    ("gap",),
    ("cmd", "cat profile.yml"),
    ("out", [seg("role:       ", BLUE), seg("Backend · Mobile · Agentic AI Engineer")]),
    ("out", [seg("focus:      ", BLUE), seg("LangGraph agents, RAG pipelines, NestJS microservices, Flutter")]),
    ("out", [seg("education:  ", BLUE), seg("BSc Software Engineering @ Addis Ababa University "), seg("(3.76/4.0)", DIM)]),
    ("out", [seg("community:  ", BLUE), seg("A2SV alumni · competitive programmer")]),
    ("out", [seg("portfolio:  ", BLUE), seg("portfolio-latest-kappa-roan.vercel.app", BLUE)]),
    ("out", [seg("status:     ", BLUE), seg("● ", GREEN), seg("open to remote roles & freelance work", GREEN)]),
    ("gap",),
    ("cmd", "git log --oneline career"),
] + [
    ("out", [seg(h + " ", YELLOW)] + ([seg("(HEAD) ", RED)] if head else [])
     + [seg(msg.ljust(54 - (7 if head else 0))), seg(org, PURPLE)])
    for h, head, msg, org in [
        ("a7f3c21", True, "feat: agentic RAG & LangGraph workflows", "@elunic"),
        ("4e9b0d2", False, "feat: real-time chat & courses for 10K+ learners", "@aladia"),
        ("c81f5aa", False, "feat: ride-sharing app with live tracking, BLoC", "@yallagai"),
        ("9d2e6b7", False, "feat: self-service banking app for 1000+ members", "@amigos-sacco"),
        ("1b4c8e0", False, "init: DSA, problem solving & .NET backend", "@a2sv"),
    ]
] + [
    ("gap",),
    ("cmd", "echo $MOTTO"),
    ("out", [seg("\"Ship clean code. Solve hard problems. Keep learning.\"", ORANGE)]),
    ("gap",),
    ("end",),
]


def terminal():
    W = 900
    PAD_X = 22
    TOP = 62  # first baseline
    LH = 22
    FS = 14
    CW = 8.4  # forced monospace advance at 14px (via textLength)
    CHAR_T = 0.065  # seconds per typed char
    rows = len(SCRIPT)
    H = TOP + rows * LH + 6

    prompt_w = sum(len(t) for t, _, _ in PROMPT) * CW

    def tl(segs):
        n = sum(len(t) for t, _, _ in segs)
        return f'textLength="{n * CW:.1f}" lengthAdjust="spacing"'

    def tspans(segs):
        out = []
        for t, c, b in segs:
            w = ' font-weight="700"' if b else ""
            out.append(f'<tspan fill="{c}"{w}>{escape(t)}</tspan>')
        return "".join(out)

    body = []
    clips = []
    t = 0.6
    y = TOP
    for idx, item in enumerate(SCRIPT):
        kind = item[0]
        if kind == "gap":
            y += LH
            continue
        if kind == "cmd":
            cmd = item[1]
            # prompt appears instantly, then command is typed
            body.append(
                f'<g opacity="0"><set attributeName="opacity" to="1" begin="{t:.2f}s" fill="freeze"/>'
                f'<text x="{PAD_X}" y="{y}" {tl(PROMPT)} xml:space="preserve">{tspans(PROMPT)}</text></g>'
            )
            t += 0.35
            n = len(cmd)
            xs = PAD_X + prompt_w
            widths = ";".join(f"{i * CW:.1f}" for i in range(n + 1)) + ";2000"
            dur = (n + 1) * CHAR_T
            cid = f"c{idx}"
            clips.append(
                f'<clipPath id="{cid}"><rect x="{xs:.1f}" y="{y - 16}" width="0" height="{LH}">'
                f'<animate attributeName="width" values="{widths}" calcMode="discrete" '
                f'begin="{t:.2f}s" dur="{dur:.2f}s" fill="freeze"/></rect></clipPath>'
            )
            body.append(
                f'<text x="{xs:.1f}" y="{y}" fill="#f0f6fc" textLength="{n * CW:.1f}" lengthAdjust="spacing" clip-path="url(#{cid})" xml:space="preserve">{escape(cmd)}</text>'
            )
            # cursor following the typing
            cx = ";".join(f"{xs + i * CW:.1f}" for i in range(n + 1))
            body.append(
                f'<rect x="{xs:.1f}" y="{y - 13}" width="8" height="16" fill="{GREEN}" opacity="0">'
                f'<set attributeName="opacity" to="0.85" begin="{t - 0.35:.2f}s"/>'
                f'<animate attributeName="x" values="{cx}" calcMode="discrete" begin="{t:.2f}s" dur="{n * CHAR_T:.2f}s" fill="freeze"/>'
                f'<set attributeName="opacity" to="0" begin="{t + dur + 0.25:.2f}s" fill="freeze"/>'
                f"</rect>"
            )
            t += dur + 0.35
            y += LH
            continue
        if kind == "out":
            body.append(
                f'<g opacity="0"><set attributeName="opacity" to="1" begin="{t:.2f}s" fill="freeze"/>'
                f'<text x="{PAD_X}" y="{y}" {tl(item[1])} xml:space="preserve">{tspans(item[1])}</text></g>'
            )
            t += 0.12
            y += LH
            continue
        if kind == "end":
            t += 0.3
            body.append(
                f'<g opacity="0"><set attributeName="opacity" to="1" begin="{t:.2f}s" fill="freeze"/>'
                f'<text x="{PAD_X}" y="{y}" {tl(PROMPT)} xml:space="preserve">{tspans(PROMPT)}</text>'
                f'<rect x="{PAD_X + prompt_w:.1f}" y="{y - 13}" width="8" height="16" fill="{GREEN}">'
                f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1.1s" repeatCount="indefinite"/>'
                f"</rect></g>"
            )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Terminal: whoami - Betselot Kidane, Software Engineer">
  <title>betselot@addis: ~</title>
  <defs>{''.join(clips)}</defs>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="{BG}" stroke="{BORDER}"/>
  <path d="M12.5 0.5 H{W - 12.5} a12 12 0 0 1 12 12 V34 H0.5 V12.5 a12 12 0 0 1 12-12z" fill="#161b22"/>
  <line x1="0.5" y1="34" x2="{W - 0.5}" y2="34" stroke="{BORDER}"/>
  <circle cx="22" cy="17" r="6" fill="#ff5f57"/>
  <circle cx="42" cy="17" r="6" fill="#febc2e"/>
  <circle cx="62" cy="17" r="6" fill="#28c840"/>
  <text x="{W / 2}" y="22" text-anchor="middle" font-family="{FONT}" font-size="12.5" fill="{DIM}">betselot@addis: ~ — zsh</text>
  <g font-family="{FONT}" font-size="{FS}">
    {chr(10).join('    ' + b for b in body).strip()}
  </g>
</svg>
"""
    with open(os.path.join(OUT, "terminal.svg"), "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"terminal: {W}x{H}, runs {t:.1f}s")


banner()
terminal()
