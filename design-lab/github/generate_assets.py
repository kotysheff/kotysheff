"""Generate GitHub-native SVG assets for the four preview branches."""

from base64 import b64encode
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SHELTER = b64encode((ROOT / "assets/last-train/shelter.png").read_bytes()).decode("ascii")
OUT = Path(__file__).resolve().parent

MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SERIF = "Georgia,'Times New Roman',serif"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif"


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def text(x, y, value, fill, size, weight=400, family=SANS, anchor="start", extra=""):
    return (
        f'<text x="{x}" y="{y}" fill="{fill}" font-family="{family}" font-size="{size}" '
        f'font-weight="{weight}" text-anchor="{anchor}"{extra}>{escape(value)}</text>'
    )


def svg(width, height, title, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">\n'
        f'<title>{escape(title)}</title>\n'
        + "\n".join(body)
        + "\n</svg>\n"
    )


SPLIT = {
    "light": {
        "left": "#e4eefb", "border": "#cfd6df", "ink": "#171c24", "muted": "#5d6877",
        "accent": "#1d5fa8", "node": "#f7f8fa", "node_border": "#cfd6df",
    },
    "dark": {
        "left": "#101923", "border": "#30363d", "ink": "#e6edf3", "muted": "#8b949e",
        "accent": "#79c0ff", "node": "#0d1117", "node_border": "#30363d",
    },
}


def split_image(theme_name):
    theme = SPLIT[theme_name]
    x, y, w, h = 548, 1, 311, 348
    return (
        f'<image href="data:image/png;base64,{SHELTER}" x="{x}" y="{y}" width="{w}" height="{h}" '
        f'preserveAspectRatio="xMidYMid slice" clip-path="url(#card)"/>'
    )


def split_desktop(theme_name):
    t = SPLIT[theme_name]
    body = [
        '<defs><clipPath id="card"><rect x="1" y="1" width="858" height="348" rx="16"/></clipPath>'
        '<linearGradient id="shade" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#04070b" stop-opacity=".18"/>'
        '<stop offset="1" stop-color="#04070b" stop-opacity=".9"/></linearGradient></defs>',
        '<g clip-path="url(#card)">',
        f'<rect x="1" y="1" width="547" height="348" fill="{t["left"]}"/>',
        split_image(theme_name),
        '<rect x="548" y="1" width="311" height="348" fill="url(#shade)"/>',
        '</g>',
        text(30, 38, "01 / СИСТЕМЫ", t["accent"], 10, 600, MONO, extra=' letter-spacing="1"'),
        text(520, 38, "TEST · AUTOMATE", t["muted"], 10, 400, MONO, "end"),
        text(30, 96, "Проверяю,", t["ink"], 30, 650),
        text(30, 128, "что работает.", t["ink"], 30, 650),
        text(30, 158, "REST API, тест-дизайн, автотесты и небольшие", t["muted"], 13.4),
        text(30, 176, "инструменты, которые избавляют от ручной проверки.", t["muted"], 13.4),
    ]
    for label, x, width in (("request", 30, 58), ("check", 96, 46), ("report", 150, 50)):
        body += [
            f'<rect x="{x}" y="193" width="{width}" height="22" rx="4" fill="{t["node"]}" stroke="{t["node_border"]}"/>',
            text(x + 7, 208, label, t["ink"], 10, 400, MONO),
        ]
    body += [
        text(88, 208, "→", t["accent"], 11, 400, MONO),
        text(142, 208, "→", t["accent"], 11, 400, MONO),
        text(30, 258, "Python · pytest · Postman · Newman", t["muted"], 10.5, 400, MONO),
        text(30, 280, "Java · C++ / Qt · SQL", t["muted"], 10.5, 400, MONO),
        text(30, 302, "Git · GitHub Actions · Linux", t["muted"], 10.5, 400, MONO),
        text(576, 38, "02 / КАДРЫ", "#d8ad78", 10, 600, MONO, extra=' letter-spacing="1"'),
        text(840, 38, "OBSERVE · BUILD", "#f4efe6", 10, 400, MONO, "end", ' opacity=".7"'),
        text(576, 248, "Сначала", "#f4efe6", 27, 400, SERIF, extra=' font-style="italic"'),
        text(576, 278, "увидеть. Потом", "#f4efe6", 27, 400, SERIF, extra=' font-style="italic"'),
        text(576, 308, "собрать.", "#f4efe6", 27, 400, SERIF, extra=' font-style="italic"'),
        text(576, 334, "ScryX · Houdini · Nuke", "#f4efe6", 9.5, 400, MONO, extra=' opacity=".72"'),
        f'<rect x="1" y="1" width="858" height="348" rx="16" fill="none" stroke="{t["border"]}"/>',
    ]
    return svg(860, 350, "Два режима: системы и кадры", body)


def split_mobile(theme_name):
    t = SPLIT[theme_name]
    body = [
        '<defs><clipPath id="card"><rect x="1" y="1" width="358" height="468" rx="16"/></clipPath>'
        '<linearGradient id="shade" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#04070b" stop-opacity=".15"/>'
        '<stop offset="1" stop-color="#04070b" stop-opacity=".9"/></linearGradient></defs>',
        '<g clip-path="url(#card)">',
        f'<rect x="1" y="1" width="358" height="238" fill="{t["left"]}"/>',
        f'<image href="data:image/png;base64,{SHELTER}" x="1" y="239" width="358" height="230" '
        'preserveAspectRatio="xMidYMid slice"/>',
        '<rect x="1" y="239" width="358" height="230" fill="url(#shade)"/>',
        '</g>',
        text(18, 28, "01 / СИСТЕМЫ", t["accent"], 10, 600, MONO, extra=' letter-spacing="1"'),
        text(342, 28, "TEST · AUTOMATE", t["muted"], 10, 400, MONO, "end"),
        text(18, 62, "Проверяю,", t["ink"], 26, 650),
        text(18, 91, "что работает.", t["ink"], 26, 650),
        text(18, 117, "REST API, тест-дизайн, автотесты и", t["muted"], 12.5),
        text(18, 134, "небольшие инструменты для рутинных проверок.", t["muted"], 12.5),
    ]
    for label, x, width in (("request", 18, 58), ("check", 84, 46), ("report", 138, 50)):
        body += [
            f'<rect x="{x}" y="151" width="{width}" height="22" rx="4" fill="{t["node"]}" stroke="{t["node_border"]}"/>',
            text(x + 7, 166, label, t["ink"], 10, 400, MONO),
        ]
    body += [
        text(76, 166, "→", t["accent"], 11, 400, MONO),
        text(130, 166, "→", t["accent"], 11, 400, MONO),
        text(18, 197, "Python · pytest · Postman · Newman", t["muted"], 9.5, 400, MONO),
        text(18, 213, "Java · C++ / Qt · SQL", t["muted"], 9.5, 400, MONO),
        text(18, 229, "Git · GitHub Actions · Linux", t["muted"], 9.5, 400, MONO),
        text(18, 262, "02 / КАДРЫ", "#d8ad78", 10, 600, MONO, extra=' letter-spacing="1"'),
        text(342, 262, "OBSERVE · BUILD", "#f4efe6", 10, 400, MONO, "end", ' opacity=".7"'),
        text(18, 396, "Сначала увидеть.", "#f4efe6", 22, 400, SERIF, extra=' font-style="italic"'),
        text(18, 426, "Потом собрать.", "#f4efe6", 22, 400, SERIF, extra=' font-style="italic"'),
        text(18, 454, "ScryX · Houdini · Nuke", "#f4efe6", 9.5, 400, MONO, extra=' opacity=".72"'),
        f'<rect x="1" y="1" width="358" height="468" rx="16" fill="none" stroke="{t["border"]}"/>',
    ]
    return svg(360, 470, "Два режима: системы и кадры (мобильная версия)", body)


POSTER = {
    "light": {
        "paper": "#f1ece2", "ink": "#181512", "muted": "#665e52", "line": "#c9bda9",
        "accent": "#9d3d27", "frame": "#0c0d0f",
    },
    "dark": {
        "paper": "#0b0c0e", "ink": "#f0e8da", "muted": "#a69b8b", "line": "#332f29",
        "accent": "#d8ad78", "frame": "#050607",
    },
}


def poster_desktop(theme_name):
    t = POSTER[theme_name]
    body = [
        f'<rect width="860" height="380" fill="{t["paper"]}"/>',
        text(30, 42, "QA-АВТОМАТИЗАЦИЯ / CG-VFX", t["accent"], 10, 600, MONO, extra=' letter-spacing="2"'),
        text(30, 148, "koty", t["ink"], 126, 700, SERIF, extra=' letter-spacing="-7"'),
        text(30, 254, "sheff", t["ink"], 126, 700, SERIF, extra=' letter-spacing="-7"'),
        text(30, 292, "Проверяю, что работает.", t["ink"], 17, 700, SERIF),
        text(30, 314, "Смотрю, как это выглядит.", t["muted"], 17, 400, SERIF),
        f'<rect x="552" y="44" width="286" height="230" fill="{t["accent"]}"/>',
        f'<rect x="540" y="32" width="286" height="230" fill="{t["frame"]}"/>',
        f'<image href="data:image/png;base64,{SHELTER}" x="546" y="38" width="274" height="218" '
        'preserveAspectRatio="xMidYMid slice"/>',
        text(540, 286, "КАДР ИЗ ПРОФИЛЯ / 2026", t["muted"], 9, 400, MONO, extra=' letter-spacing="1"'),
        f'<path d="M30 350h800" stroke="{t["ink"]}" stroke-width="2"/>',
    ]
    return svg(860, 380, "Кинопостер: kotysheff, проверяю, что работает", body)


def poster_mobile(theme_name):
    t = POSTER[theme_name]
    body = [
        f'<rect width="360" height="610" fill="{t["paper"]}"/>',
        text(18, 28, "QA-АВТОМАТИЗАЦИЯ / CG-VFX", t["accent"], 9, 600, MONO, extra=' letter-spacing="1.5"'),
        text(18, 120, "koty", t["ink"], 94, 700, SERIF, extra=' letter-spacing="-5"'),
        text(18, 206, "sheff", t["ink"], 94, 700, SERIF, extra=' letter-spacing="-5"'),
        text(18, 240, "Проверяю, что работает.", t["ink"], 16, 700, SERIF),
        text(18, 261, "Смотрю, как это выглядит.", t["muted"], 16, 400, SERIF),
        f'<rect x="34" y="296" width="306" height="236" fill="{t["accent"]}"/>',
        f'<rect x="24" y="286" width="306" height="236" fill="{t["frame"]}"/>',
        f'<image href="data:image/png;base64,{SHELTER}" x="30" y="292" width="294" height="224" '
        'preserveAspectRatio="xMidYMid slice"/>',
        text(24, 550, "КАДР ИЗ ПРОФИЛЯ / 2026", t["muted"], 9, 400, MONO, extra=' letter-spacing="1"'),
        f'<path d="M18 580h324" stroke="{t["ink"]}" stroke-width="2"/>',
    ]
    return svg(360, 610, "Кинопостер: kotysheff (мобильная версия)", body)


def badge(label, color):
    width = 62 if label == "PUBLIC" else 44
    return svg(
        width, 18, label,
        [
            f'<rect width="{width}" height="18" rx="4" fill="{color}"/>',
            text(width / 2, 12.4, label, "#ffffff", 9.5, 600, MONO, "middle", ' letter-spacing=".3"'),
        ],
    )


def button(label, width, fill, border, color):
    return svg(
        width, 34, label,
        [
            f'<rect x=".5" y=".5" width="{width - 1}" height="33" rx="7" fill="{fill}" stroke="{border}"/>',
            text(width / 2, 21.5, label, color, 10.5, 500, MONO, "middle"),
        ],
    )


split_dir = OUT / "split" / "assets/preview/split"
for theme in ("light", "dark"):
    write(split_dir / f"hero-{theme}.svg", split_desktop(theme))
    write(split_dir / f"hero-mobile-{theme}.svg", split_mobile(theme))

poster_dir = OUT / "poster" / "assets/preview/poster"
for theme in ("light", "dark"):
    write(poster_dir / f"hero-{theme}.svg", poster_desktop(theme))
    write(poster_dir / f"hero-mobile-{theme}.svg", poster_mobile(theme))

qa_dir = OUT / "qa" / "assets/preview/qa"
write(qa_dir / "public.svg", badge("PUBLIC", "#1a7f37"))
write(qa_dir / "wip.svg", badge("WIP", "#9a6700"))
write(qa_dir / "telegram.svg", button("Telegram → @kotysheff", 186, "#2da44e", "#2da44e", "#ffffff"))
write(qa_dir / "github-light.svg", button("github.com/kotysheff", 190, "#ffffff", "#d0d7de", "#1f2328"))
write(qa_dir / "github-dark.svg", button("github.com/kotysheff", 190, "#161b22", "#30363d", "#e6edf3"))
