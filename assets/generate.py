"""Generate the profile's section titles, About card and Journey timeline (same style as header.svg).

Edit the lists in about() and journey(), then run:  python3 assets/generate.py
"""
import os
from html import escape

OUT = os.path.dirname(os.path.abspath(__file__))   # writes next to this script (assets/)
SANS = "'Segoe UI',Ubuntu,'Helvetica Neue',Arial,sans-serif"
MONO = "'Fira Code','JetBrains Mono',Consolas,monospace"
CYAN, INDIGO, PINK, GREEN, MUTED, TEXT = "#22d3ee", "#818cf8", "#e879f9", "#34d399", "#64748b", "#e2e8f0"

DEFS = f"""<defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#070b16"/><stop offset="0.55" stop-color="#0d1630"/><stop offset="1" stop-color="#121a3a"/>
    </linearGradient>
    <linearGradient id="grad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{CYAN}"/><stop offset="0.5" stop-color="{INDIGO}"/><stop offset="1" stop-color="{PINK}"/>
    </linearGradient>
    <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#94a3b8" fill-opacity="0.12"/></pattern>
  </defs>"""


def card(w, h, body, label):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">
  {DEFS}
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="url(#bg)" stroke="#334155" stroke-opacity="0.8"/>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="url(#dots)"/>
{body}
</svg>
"""


def section(num, title, color):
    w, h = 1200, 72
    tw = len(title) * 15.5 + 120       # end of the title, where the circuit line starts
    body = f"""  <text x="34" y="46" font-family="{MONO}" font-size="16" fill="{MUTED}">{num}</text>
  <text x="72" y="47" font-family="{SANS}" font-size="26" font-weight="800" fill="url(#grad)" letter-spacing="2">{escape(title)}</text>
  <path id="line" d="M {tw} 36 H {w-150} L {w-125} 22 H {w-40}" fill="none" stroke="#334155" stroke-width="2"/>
  <circle cx="{w-40}" cy="22" r="5" fill="#0f172a" stroke="{color}" stroke-width="2">
    <animate attributeName="stroke-opacity" values="1;0.3;1" dur="2s" repeatCount="indefinite"/>
  </circle>
  <circle r="4" fill="{color}"><animateMotion dur="3.2s" repeatCount="indefinite"><mpath href="#line"/></animateMotion></circle>
  <circle r="3" fill="{color}" opacity="0.6"><animateMotion dur="3.2s" begin="1.6s" repeatCount="indefinite"><mpath href="#line"/></animateMotion></circle>"""
    return card(w, h, body, title)


def about():
    w, h = 1200, 330
    panels = [
        ("EDUCATION", CYAN, ["B.Sc. Computer Science", "Major: Artificial Intelligence",
                             "Misr International University", "Cairo · Graduated Jul 2026"]),
        ("DIPLOMAS & CERTS", INDIGO, ["ROS 2 & Robotics Diploma", "Embedded Linux Diploma (accredited)",
                              "Embedded Systems Program · Edges", "Cisco Network Security"]),
        ("EXPERIENCE", PINK, ["ML Intern · Elevvo", "ML Intern · Prodigy InfoTech",
                              "ML Intern · Codveda", "Field Technical Support Intern · EGPC"]),
    ]
    out = []
    pw, gap, x0, y0, ph = 360, 24, 36, 30, 190
    for i, (title, col, lines) in enumerate(panels):
        x = x0 + i * (pw + gap)
        out.append(f'  <rect x="{x}" y="{y0}" width="{pw}" height="{ph}" rx="14" fill="#020617" fill-opacity="0.55" stroke="{col}" stroke-opacity="0.45"/>')
        out.append(f'  <rect x="{x}" y="{y0}" width="5" height="{ph}" rx="2.5" fill="{col}"><animate attributeName="opacity" values="1;0.35;1" dur="{2.4 + i*0.4}s" repeatCount="indefinite"/></rect>')
        out.append(f'  <text x="{x+26}" y="{y0+38}" font-family="{MONO}" font-size="14" fill="{col}" letter-spacing="3" font-weight="700">{escape(title)}</text>')
        for j, line in enumerate(lines):
            weight = "700" if j == 0 else "400"
            fill = TEXT if j == 0 else "#cbd5e1"
            out.append(f'  <text x="{x+26}" y="{y0+76+j*30}" font-family="{SANS}" font-size="{17 if j == 0 else 15}" font-weight="{weight}" fill="{fill}">{escape(line)}</text>')
    stats = [("30+", "public projects"), ("4", "certifications"), ("4", "internships"), ("98.8%", "best model accuracy"), ("13", "ROS 2 packages")]
    sw = (w - 72) / len(stats)
    for i, (num, lab) in enumerate(stats):
        cx = 36 + sw * i + sw / 2
        out.append(f'  <text x="{cx}" y="270" text-anchor="middle" font-family="{SANS}" font-size="30" font-weight="800" fill="url(#grad)">{escape(num)}'
                   f'<animate attributeName="opacity" values="0.55;1;0.55" dur="3s" begin="{i*0.5}s" repeatCount="indefinite"/></text>')
        out.append(f'  <text x="{cx}" y="296" text-anchor="middle" font-family="{MONO}" font-size="12.5" fill="{MUTED}" letter-spacing="1">{escape(lab.upper())}</text>')
        if i:
            out.append(f'  <line x1="{36 + sw*i}" y1="248" x2="{36 + sw*i}" y2="300" stroke="#334155"/>')
    return card(w, h, "\n".join(out), "About Zeyad Tantawy")


def journey():
    w, h = 1200, 300
    items = [
        ("2025", "ML internships", "Elevvo · Prodigy · Codveda", CYAN),
        ("2025", "EGPC", "Field technical support", CYAN),
        ("2025", "Embedded Systems", "Edges for Training", CYAN),
        ("2026", "Cisco", "Network Security", INDIGO),
        ("2026", "Embedded Linux", "Diploma · accredited", INDIGO),
        ("2026", "B.Sc. graduate", "CS (AI) · MIU", INDIGO),
        ("2026", "ROS 2 & Robotics", "Diploma", PINK),
        ("NEXT", "Edge AI", "AI on embedded & robots", GREEN),
    ]
    n = len(items)
    x0, x1, y = 118, w - 118, 150
    step = (x1 - x0) / (n - 1)
    dur = 8.0
    out = [f'  <path id="track" d="M {x0} {y} H {x1}" stroke="#334155" stroke-width="3" fill="none"/>',
           f'  <path d="M {x0} {y} H {x1}" stroke="url(#grad)" stroke-width="3" fill="none" stroke-dasharray="{x1-x0}" stroke-dashoffset="{x1-x0}">'
           f'<animate attributeName="stroke-dashoffset" values="{x1-x0};0;0" keyTimes="0;0.85;1" dur="{dur}s" repeatCount="indefinite"/></path>',
           f'  <circle r="6" fill="#fff"><animateMotion dur="{dur}s" keyPoints="0;1;1" keyTimes="0;0.85;1" calcMode="linear" repeatCount="indefinite"><mpath href="#track"/></animateMotion></circle>']
    for i, (year, title, sub, col) in enumerate(items):
        x = x0 + i * step
        t = 0.85 * i / (n - 1)                       # when the light reaches this milestone
        up = i % 2 == 0
        ty = y - 62 if up else y + 50
        out.append(f'  <line x1="{x}" y1="{y}" x2="{x}" y2="{y - 24 if up else y + 24}" stroke="{col}" stroke-opacity="0.5"/>')
        out.append(f'  <circle cx="{x}" cy="{y}" r="11" fill="#0f172a" stroke="{col}" stroke-width="2.5"/>')
        out.append(f'  <circle cx="{x}" cy="{y}" r="5" fill="{col}" opacity="0.25">'
                   f'<animate attributeName="opacity" values="0.25;0.25;1;1;0.25" keyTimes="0;{t:.3f};{min(t+0.02,0.97):.3f};0.97;1" dur="{dur}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="r" values="5;5;8;5;5" keyTimes="0;{t:.3f};{min(t+0.03,0.97):.3f};0.97;1" dur="{dur}s" repeatCount="indefinite"/></circle>')
        out.append(f'  <text x="{x}" y="{ty - 22}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{col}" letter-spacing="2" font-weight="700">{year}</text>')
        out.append(f'  <text x="{x}" y="{ty}" text-anchor="middle" font-family="{SANS}" font-size="15.5" font-weight="700" fill="{TEXT}">{escape(title)}</text>')
        out.append(f'  <text x="{x}" y="{ty + 20}" text-anchor="middle" font-family="{SANS}" font-size="12.5" fill="#94a3b8">{escape(sub)}</text>')
    return card(w, h, "\n".join(out), "Journey timeline")


os.makedirs(OUT, exist_ok=True)
sections = [("01", "ABOUT ME", CYAN), ("02", "FEATURED PROJECTS", INDIGO), ("03", "MORE PROJECTS", PINK),
            ("04", "TECH STACK", CYAN), ("05", "JOURNEY", INDIGO), ("06", "CONTRIBUTIONS", GREEN)]
for num, title, col in sections:
    name = "section-" + title.lower().replace(" ", "-") + ".svg"
    open(os.path.join(OUT, name), "w").write(section(num, title, col))
open(os.path.join(OUT, "about.svg"), "w").write(about())
open(os.path.join(OUT, "journey.svg"), "w").write(journey())
print(sorted(os.listdir(OUT)))
