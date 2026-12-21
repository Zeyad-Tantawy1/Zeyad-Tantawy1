"""Generate the project cards, mini cards, tech-stack card and contact buttons (same style as header.svg).

Inputs live in assets/src/ (screenshot thumbnails, skill icon sets). Run:  python3 assets/generate_cards.py
"""
import base64
import os
import re
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "src")
SANS = "'Segoe UI',Ubuntu,'Helvetica Neue',Arial,sans-serif"
MONO = "'Fira Code','JetBrains Mono',Consolas,monospace"
CYAN, INDIGO, PINK, GREEN, AMBER, MUTED, TEXT = "#22d3ee", "#818cf8", "#e879f9", "#34d399", "#fbbf24", "#64748b", "#e2e8f0"


def defs(uid):
    return f"""<defs>
    <linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#070b16"/><stop offset="0.55" stop-color="#0d1630"/><stop offset="1" stop-color="#121a3a"/>
    </linearGradient>
    <linearGradient id="gr{uid}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{CYAN}"/><stop offset="0.5" stop-color="{INDIGO}"/><stop offset="1" stop-color="{PINK}"/>
    </linearGradient>
    <pattern id="dt{uid}" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#94a3b8" fill-opacity="0.12"/></pattern>
  </defs>"""


def frame(w, h, uid, body, label, accent):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">
  {defs(uid)}
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="url(#bg{uid})" stroke="{accent}" stroke-opacity="0.35"/>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="url(#dt{uid})"/>
{body}
</svg>
"""


def chips(x, y, items, color, size=13):
    out, cx = [], x
    for it in items:
        w = len(it) * size * 0.62 + 22
        out.append(f'  <rect x="{cx:.1f}" y="{y}" width="{w:.1f}" height="26" rx="13" fill="{color}" fill-opacity="0.12" stroke="{color}" stroke-opacity="0.45"/>')
        out.append(f'  <text x="{cx + w/2:.1f}" y="{y+17.5}" text-anchor="middle" font-family="{MONO}" font-size="{size}" fill="{color}">{escape(it)}</text>')
        cx += w + 8
    return "\n".join(out)


def b64(path, mime):
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()


# ---------- illustrations for projects without screenshots ----------
def art_vfd(x, y, w, h):
    cx = x + w / 2
    return f"""  <g>
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#020617" fill-opacity="0.6"/>
    <path id="uart" d="M {cx-120} {y+h/2} H {cx+120}" stroke="{AMBER}" stroke-opacity="0.5" stroke-width="2" stroke-dasharray="6 6"/>
    <circle r="5" fill="{AMBER}"><animateMotion dur="1.8s" repeatCount="indefinite"><mpath xlink:href="#uart"/></animateMotion></circle>
    <circle r="5" fill="{CYAN}"><animateMotion dur="1.8s" begin="0.9s" repeatCount="indefinite" keyPoints="1;0" keyTimes="0;1"><mpath xlink:href="#uart"/></animateMotion></circle>
    <text x="{cx}" y="{y+h/2-12}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{AMBER}">UART · 0xAA frame + checksum</text>
    <rect x="{cx-230}" y="{y+h/2-48}" width="110" height="96" rx="10" fill="#0f172a" stroke="{AMBER}" stroke-width="2"/>
    <text x="{cx-175}" y="{y+h/2-6}" text-anchor="middle" font-family="{MONO}" font-size="15" font-weight="700" fill="{TEXT}">CONTROL</text>
    <text x="{cx-175}" y="{y+h/2+16}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{MUTED}">ATmega32</text>
    <rect x="{cx+120}" y="{y+h/2-48}" width="110" height="96" rx="10" fill="#0f172a" stroke="{CYAN}" stroke-width="2"/>
    <text x="{cx+175}" y="{y+h/2-6}" text-anchor="middle" font-family="{MONO}" font-size="15" font-weight="700" fill="{TEXT}">HMI</text>
    <text x="{cx+175}" y="{y+h/2+16}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{MUTED}">LCD · keypad</text>
    <line x1="{cx-175}" y1="{y+h/2+48}" x2="{cx-175}" y2="{y+h-58}" stroke="{PINK}" stroke-opacity="0.6"/>
    <rect x="{cx-225}" y="{y+h-58}" width="100" height="30" rx="6" fill="#0f172a" stroke="{PINK}"/>
    <text x="{cx-175}" y="{y+h-38}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{PINK}">I2C EEPROM</text>
    <text x="{cx-110}" y="{y+h-38}" font-family="{MONO}" font-size="12" fill="{AMBER}">DTC P001 · P002<animate attributeName="opacity" values="1;0.3;1" dur="1.4s" repeatCount="indefinite"/></text>
    <text x="{cx+175}" y="{y+h-22}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{CYAN}">T:29C D:8cm</text>
  </g>"""


def art_door(x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    return f"""  <g>
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#020617" fill-opacity="0.6"/>
    <circle cx="{cx}" cy="{cy-8}" r="46" fill="none" stroke="#94a3b8" stroke-opacity="0.5" stroke-width="2"/>
    <circle cx="{cx-16}" cy="{cy-16}" r="4" fill="#94a3b8"/><circle cx="{cx+16}" cy="{cy-16}" r="4" fill="#94a3b8"/>
    <path d="M {cx-16} {cy+10} Q {cx} {cy+22} {cx+16} {cy+10}" fill="none" stroke="#94a3b8" stroke-width="2"/>
    <rect x="{cx-66}" y="{cy-74}" width="132" height="132" rx="6" fill="none" stroke="{GREEN}" stroke-width="2.5"/>
    <rect x="{cx-66}" y="{cy-96}" width="150" height="22" rx="4" fill="{GREEN}"/>
    <text x="{cx-60}" y="{cy-80}" font-family="{MONO}" font-size="12" font-weight="700" fill="#022c22">known · 0.97</text>
    <rect x="{cx-66}" y="{cy-74}" width="132" height="3" fill="{GREEN}" opacity="0.8"><animate attributeName="y" values="{cy-74};{cy+55};{cy-74}" dur="2.4s" repeatCount="indefinite"/></rect>
    <g transform="translate({cx+130},{cy+30})">
      <rect x="-50" y="-20" width="100" height="40" rx="10" fill="#0f172a" stroke="{CYAN}"/>
      <text x="0" y="5" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{CYAN}">Telegram ✉</text>
      <animateTransform attributeName="transform" type="translate" values="{cx+130},{cy+30};{cx+130},{cy+24};{cx+130},{cy+30}" dur="2s" repeatCount="indefinite"/>
    </g>
    <text x="{cx-140}" y="{cy+40}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{MUTED}">YOLOv5-face</text>
  </g>"""


def art_spam(x, y, w, h):
    bars = [("RF", 98.7, CYAN), ("SVM", 98.2, INDIGO), ("GRU", 98.2, PINK), ("LSTM", 98.1, PINK), ("NB", 95.6, MUTED)]
    bx, by, bw = x + w / 2 - 50, y + 34, 180
    out = [f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#020617" fill-opacity="0.6"/>',
           f'  <g transform="translate({x+60},{y+h/2-42})"><rect width="120" height="84" rx="8" fill="#0f172a" stroke="{CYAN}" stroke-width="2"/>'
           f'<path d="M0 4 L60 48 L120 4" fill="none" stroke="{CYAN}" stroke-width="2"/>'
           f'<text x="60" y="110" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{MUTED}">EN + AR</text></g>']
    for i, (name, val, col) in enumerate(bars):
        yy = by + i * 34
        ln = bw * (val - 90) / 10
        out.append(f'  <text x="{bx}" y="{yy+15}" font-family="{MONO}" font-size="12" fill="{MUTED}">{name}</text>')
        out.append(f'  <rect x="{bx+48}" y="{yy+3}" width="0" height="16" rx="5" fill="{col}" fill-opacity="0.8">'
                   f'<animate attributeName="width" values="0;{ln:.0f};{ln:.0f}" keyTimes="0;0.4;1" dur="4s" begin="{i*0.2}s" repeatCount="indefinite"/></rect>')
        out.append(f'  <text x="{bx+48+bw+8}" y="{yy+15}" font-family="{MONO}" font-size="12" fill="{TEXT}">{val}%</text>')
    return "\n".join(out)


def featured(key, tag, color, title, lines, chip_items, art=None, thumb=None):
    w, h = 580, 470
    uid = key
    ix, iy, iw, ih = 20, 20, w - 40, 250
    if thumb:
        pic = (f'  <clipPath id="cl{uid}"><rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" rx="12"/></clipPath>\n'
               f'  <image x="{ix}" y="{iy}" width="{iw}" height="{ih}" preserveAspectRatio="xMidYMid slice" clip-path="url(#cl{uid})" '
               f'xlink:href="{b64(thumb, "image/jpeg")}"/>\n'
               f'  <rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" rx="12" fill="none" stroke="#1e293b"/>')
    else:
        pic = art(ix, iy, iw, ih)
    tagw = len(tag) * 7.6 + 24
    body = [pic,
            f'  <rect x="{ix+12}" y="{iy+12}" width="{tagw:.0f}" height="24" rx="12" fill="#020617" fill-opacity="0.85" stroke="{color}"/>',
            f'  <text x="{ix+12+tagw/2:.0f}" y="{iy+28}" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1" fill="{color}">{escape(tag)}</text>',
            f'  <text x="24" y="{iy+ih+40}" font-family="{SANS}" font-size="23" font-weight="800" fill="url(#gr{uid})">{escape(title)}</text>']
    for j, ln in enumerate(lines):
        body.append(f'  <text x="24" y="{iy+ih+70+j*24}" font-family="{SANS}" font-size="15" fill="#cbd5e1">{escape(ln)}</text>')
    body.append(chips(24, h - 62, chip_items, color, 12))
    body.append(f'  <text x="{w-24}" y="{h-24}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{color}">view repo →'
                f'<animate attributeName="opacity" values="1;0.45;1" dur="2.2s" repeatCount="indefinite"/></text>')
    return frame(w, h, uid, "\n".join(body), title, color)


def mini(key, area, color, title, line, metric):
    w, h = 380, 128
    uid = key
    body = [f'  <rect x="1" y="1" width="6" height="{h-2}" rx="3" fill="{color}"/>',
            f'  <text x="26" y="32" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{color}" font-weight="700">{escape(area)}</text>',
            f'  <text x="26" y="62" font-family="{SANS}" font-size="18" font-weight="800" fill="{TEXT}">{escape(title)}</text>',
            f'  <text x="26" y="88" font-family="{SANS}" font-size="13.5" fill="#94a3b8">{escape(line)}</text>',
            f'  <text x="26" y="112" font-family="{MONO}" font-size="12" fill="{color}" opacity="0.8">view repo →</text>']
    if metric:
        body.append(f'  <text x="{w-20}" y="34" text-anchor="end" font-family="{SANS}" font-size="20" font-weight="800" fill="url(#gr{uid})">{escape(metric)}</text>')
    return frame(w, h, uid, "\n".join(body), title, color)


def iconset(path, x, y, height):
    s = open(path).read()
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s)
    vw, vh = float(m.group(1)), float(m.group(2))
    width = height * vw / vh
    s = re.sub(r"<svg\b[^>]*>", f'<svg x="{x}" y="{y}" width="{width:.1f}" height="{height}" viewBox="0 0 {vw:g} {vh:g}" fill="none">', s, count=1)
    return s, width


def tech():
    w, h = 1200, 470
    rows = [("LANGUAGES", CYAN, "lang", []),
            ("AI / ML", INDIGO, "ai", ["YOLOv5", "Keras", "Pandas", "NumPy"]),
            ("EMBEDDED & LINUX", AMBER, "emb", ["Yocto", "QEMU", "BitBake", "AVR", "UART·SPI·I2C·ADC·PWM"]),
            ("ROBOTICS", PINK, "rob", ["ROS 2 Jazzy", "Nav2", "SLAM Toolbox", "Gazebo Harmonic", "URDF/Xacro"]),
            ("ALSO", GREEN, "also", [])]
    out = []
    for i, (label, col, icons, extra) in enumerate(rows):
        y = 28 + i * 88
        out.append(f'  <text x="40" y="{y+36}" font-family="{MONO}" font-size="14" font-weight="700" letter-spacing="2" fill="{col}">{escape(label)}</text>')
        out.append(f'  <line x1="40" y1="{y+50}" x2="230" y2="{y+50}" stroke="{col}" stroke-opacity="0.35"/>')
        svg, iw = iconset(os.path.join(SRC, f"icons-{icons}.svg"), 250, y + 6, 52)
        out.append(svg)
        if extra:
            out.append(chips(250 + iw + 24, y + 19, extra, col, 12.5))
        if i < len(rows) - 1:
            out.append(f'  <line x1="40" y1="{y+80}" x2="{w-40}" y2="{y+80}" stroke="#1e293b"/>')
    return frame(w, h, "tech", "\n".join(out), "Tech stack", CYAN)


def button(key, label, sub, color, icon_path):
    w, h = 300, 64
    body = [f'  <circle cx="34" cy="32" r="18" fill="{color}" fill-opacity="0.15" stroke="{color}"/>',
            f'  <path d="{icon_path}" fill="{color}" transform="translate(22,20) scale(1)"/>',
            f'  <text x="66" y="29" font-family="{SANS}" font-size="16" font-weight="800" fill="{TEXT}">{escape(label)}</text>',
            f'  <text x="66" y="48" font-family="{MONO}" font-size="11.5" fill="#94a3b8">{escape(sub)}</text>',
            f'  <text x="{w-20}" y="38" text-anchor="end" font-family="{MONO}" font-size="16" fill="{color}">→<animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/></text>']
    return frame(w, h, key, "\n".join(body), label, color)


ICON_IN = "M5 9h3v10H5zM6.5 4a1.75 1.75 0 110 3.5 1.75 1.75 0 010-3.5zM10 9h2.9v1.4h.04c.4-.76 1.38-1.56 2.84-1.56 3.04 0 3.6 2 3.6 4.6V19h-3v-4.9c0-1.17-.02-2.68-1.63-2.68-1.64 0-1.89 1.28-1.89 2.6V19H10z"
ICON_MAIL = "M3 6h18v12H3zM3 6l9 7 9-7"
ICON_WEB = "M12 2a10 10 0 100 20 10 10 0 000-20zm6.9 6h-2.95a15.6 15.6 0 00-1.38-3.56A8.03 8.03 0 0118.9 8zM12 4.04c.83 1.2 1.48 2.53 1.91 3.96h-3.82c.43-1.43 1.08-2.76 1.91-3.96zM4.26 14a7.8 7.8 0 010-4h3.38a16.5 16.5 0 000 4zm.84 2h2.95c.32 1.25.78 2.45 1.38 3.56A8 8 0 015.1 16zm2.95-8H5.1a8 8 0 014.33-3.56C8.83 5.55 8.37 6.75 8.05 8zM12 19.96A14.1 14.1 0 0110.09 16h3.82A14.1 14.1 0 0112 19.96zM14.34 14H9.66a14.7 14.7 0 010-4h4.68a14.7 14.7 0 010 4zm.25 5.56c.6-1.11 1.06-2.31 1.38-3.56h2.95a8.03 8.03 0 01-4.33 3.56zM16.36 14a16.5 16.5 0 000-4h3.38a7.8 7.8 0 010 4z"
ICON_PIN = "M12 2a7 7 0 00-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 00-7-7zm0 9.5A2.5 2.5 0 1112 6.5a2.5 2.5 0 010 5z"

FEATURED = [
    ("nav", "ROBOTICS · ROS 2", CYAN, "Autonomous Navigation with Nav2",
     ["SLAM map of a 20 × 12 m building; Nav2 + AMCL reach 3/3 goals.",
      "Live Tkinter + Matplotlib dashboard sends and cancels goals."],
     ["ROS 2 Jazzy", "Nav2", "SLAM Toolbox", "Gazebo", "Python"], None, "nav.jpg"),
    ("lidar", "ROBOTICS · SIMULATION", PINK, "LiDAR Obstacle Avoidance Robot",
     ["Differential-drive robot with a 360° LiDAR, built in URDF/Xacro.",
      "Odometry within 0.28 m / 3° over 18 m after a wheel-slip fix."],
     ["ROS 2", "Gazebo Harmonic", "URDF/Xacro", "ros_gz_bridge"], None, "lidar.jpg"),
    ("iot", "EMBEDDED LINUX", INDIGO, "IoT Monitoring · Yocto + Qt6",
     ["C++ client in a custom Yocto image on QEMU + Qt6 server GUI.",
      "TCP and UDP through abstract Socket / Channel classes."],
     ["C++17", "Yocto", "QEMU", "Qt6", "Sockets"], None, "iot.jpg"),
    ("vfd", "EMBEDDED · AVR", AMBER, "Vehicle Fault Detection & Logging",
     ["Two ATmega32 ECUs over a checksummed UART protocol.",
      "Fault codes logged in an I2C EEPROM; tested on simavr."],
     ["Embedded C", "AVR", "UART", "I2C", "PWM"], art_vfd, None),
    ("door", "AI · COMPUTER VISION", GREEN, "Smart Door Recognition",
     ["YOLOv5-face detection, dlib alignment, embedding matching.",
      "Access log + Telegram photo alert for unknown visitors."],
     ["Python", "YOLOv5", "dlib", "OpenCV", "Telegram"], art_door, None),
    ("spam", "AI · NLP", CYAN, "English & Arabic Spam Detection",
     ["193,852 English + 1,250 Arabic emails; TF-IDF vs LSTM / GRU.",
      "Up to 98.7% (English) and 98.8% (Arabic) accuracy."],
     ["Python", "scikit-learn", "TensorFlow", "NLTK"], art_spam, None),
]
MINI = [
    ("heart", "AI · ML", INDIGO, "Heart Disease Pipeline", "Tuned Random Forest + Streamlit app", "AUC 0.85"),
    ("rock", "AI · VISION", INDIGO, "Digital Rock Classification", "53 rock types from texture features", "95.1%"),
    ("gesture", "AI · DEEP LEARNING", INDIGO, "Hand Gesture CNN", "LeapGestRecog, 20,000 images", "99.1%"),
    ("health", "AI · ML", INDIGO, "Healthcare Test Classifier", "PSO-tuned SVM on 50K records", "PSO"),
    ("credit", "AI · ML", INDIGO, "Credit Approval + GA", "Genetic-algorithm feature selection", "777K rows"),
    ("movie", "AI · RECSYS", INDIGO, "Movie Recommender", "Item-based collaborative filtering", "MAE 0.81"),
    ("home", "EMBEDDED", AMBER, "Smart Home Automation", "ATmega32 · MCAL / HAL / APP layers", "PWM·ADC"),
    ("watch", "EMBEDDED", AMBER, "AVR Stopwatch", "Interrupt-driven, 6-digit multiplexing", "ISR"),
    ("turtle", "ROBOTICS", PINK, "Smart Turtle Controller", "ROS 2 messages, parameters, services", "ROS 2"),
    ("tour", "WEB", GREEN, "EgyptExploreHub", "Node.js · MongoDB · JWT auth", "Express"),
    ("clinic", "WEB · AI", GREEN, "Clinical Note Analysis", "PHP MVC forum + Gemini analysis", "Gemini"),
    ("intern", "INTERNSHIPS", CYAN, "13 internship tasks", "Elevvo · Prodigy InfoTech · Codveda", "ML"),
]

if __name__ == "__main__":
    for key, tag, col, title, lines, chip_items, art, thumb in FEATURED:
        svg = featured(key, tag, col, title, lines, chip_items, art, os.path.join(SRC, thumb) if thumb else None)
        open(os.path.join(HERE, f"card-{key}.svg"), "w").write(svg)
    for args in MINI:
        open(os.path.join(HERE, f"mini-{args[0]}.svg"), "w").write(mini(*args))
    open(os.path.join(HERE, "tech.svg"), "w").write(tech())
    open(os.path.join(HERE, "btn-linkedin.svg"), "w").write(button("li", "LinkedIn", "zeyad-tantawy", "#38bdf8", ICON_IN))
    open(os.path.join(HERE, "btn-email.svg"), "w").write(button("em", "Email", "zeyadtantawy1@gmail.com", PINK, ICON_MAIL))
    open(os.path.join(HERE, "btn-location.svg"), "w").write(button("lo", "Cairo, Egypt", "open to opportunities", GREEN, ICON_PIN))
    open(os.path.join(HERE, "btn-portfolio.svg"), "w").write(button("pf", "Portfolio", "zeyad-tantawy1.github.io", CYAN, ICON_WEB))
    print("generated", len(FEATURED), "cards,", len(MINI), "mini cards, tech, 3 buttons")
