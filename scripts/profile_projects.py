"""Single source for project cards; run this file after editing PROJECTS."""

from html import escape
from pathlib import Path

CARDS_DIR = Path(__file__).resolve().parents[1] / "assets/last-train/cards"

PROJECTS = [
    {
        "slug": "ScryX",
        "name": "ScryX",
        "label": "ПРОТОТИП",
        "icon": "M2 5h20v14H2zM5 13h3l3-4 3 6 3-4h3",
        "accent": "#d8ad78",
        "wide": True,
        "desktop": ["Просмотр CG/VFX-последовательностей", "и эксперименты с проверкой кадров"],
        "mobile": ["Проверка кадров и просмотр", "CG/VFX-последовательностей"],
        "tags": ["Python", "PySide6", "OpenImageIO", "NumPy"],
    },
    {
        "slug": "booking-bot",
        "name": "Booking Bot",
        "label": "Telegram-бот",
        "icon": "M3 6h18v15H3zM8 3v5m8-5v5M3 11h18M8 16h3m3 0h3",
        "accent": "#99bcae",
        "wide": False,
        "desktop": ["Запись на услуги и напоминания"],
        "mobile": ["Запись на услуги", "и напоминания"],
        "tags": ["Python", "aiogram", "SQLite"],
    },
    {
        "slug": "doc_validator",
        "name": "DocValidator",
        "label": "Утилита",
        "icon": "M6 3h8l4 4v14H6zM14 3v5h4M9 14l2 2 4-4",
        "accent": "#9db9d8",
        "wide": False,
        "desktop": ["Проверка папки по заданным правилам"],
        "mobile": ["Проверка папки", "по правилам"],
        "tags": ["Python", "tkinter", "pytest"],
    },
    {
        "slug": "loglens-cli",
        "name": "LogLens",
        "label": "В разработке",
        "icon": "M3 7h10m-10 5h7m-7 5h8m7-3a4 4 0 1 1-8 0 4 4 0 0 1 8 0m-1 3 4 4",
        "accent": "#d4a0a9",
        "wide": False,
        "desktop": ["Модели логов, валидация и тесты"],
        "mobile": ["Модели логов,", "валидация и тесты"],
        "tags": ["Python", "pytest"],
    },
    {
        "slug": "qt-3d-studio-orders",
        "name": "3D Studio Orders",
        "label": "Учебный проект",
        "icon": "M12 3l8 5v8l-8 5-8-5V8zM4 8l8 5 8-5m-8 5v8",
        "accent": "#b5a6d7",
        "wide": False,
        "desktop": ["Приложение для учёта заказов 3D-студии"],
        "mobile": ["Учёт заказов", "3D-студии"],
        "tags": ["C++", "Qt Widgets", "CMake"],
    },
    {
        "slug": "restful-booker-api-tests",
        "name": "Restful Booker",
        "label": "Практика",
        "icon": "M3 5h18v14H3zM7 10l3 2-3 2m6 0h4",
        "accent": "#d8ad78",
        "wide": False,
        "desktop": ["Тесты REST API и отчёт по дефектам"],
        "mobile": ["Тесты REST API", "и отчёт по дефектам"],
        "tags": ["Postman", "Newman", "GitHub Actions"],
    },
    {
        "slug": "travelwisebot",
        "name": "TravelWise",
        "label": "Telegram-бот",
        "icon": "M12 21s6-6 6-12a6 6 0 0 0-12 0c0 6 6 12 6 12zM12 7v4m-2-2h4",
        "accent": "#9db9d8",
        "wide": False,
        "desktop": ["Планирование поездок и прогноз погоды"],
        "mobile": ["Поездки и прогноз", "погоды"],
        "tags": ["Python", "aiogram", "SQLite"],
    },
]

TAG_WIDTHS = {
    "Python": (50, 55),
    "PySide6": (56, 55),
    "OpenImageIO": (81, 78),
    "NumPy": (44, 43),
    "aiogram": (56, 62),
    "SQLite": (50, 55),
    "tkinter": (56, 62),
    "pytest": (50, 55),
    "C++": (32, 35),
    "Qt Widgets": (74, 82),
    "CMake": (44, 48),
    "Postman": (56, 62),
    "Newman": (50, 55),
    "GitHub Actions": (99, 110),
}

SCRYX_MOBILE_TAG_WIDTHS = {"Python": 49, "PySide6": 55, "OpenImageIO": 78, "NumPy": 43}

THEMES = {
    "light": {
        "bg": "#f8f9fc",
        "border": "#b7c1d1",
        "icon_bg": "#e8edf5",
        "title": "#202a3a",
        "description": "#43536a",
        "tag_text": "#202a3a",
        "tag_fills": ("#dce8f8", "#ece4f8", "#d9eee8"),
        "graph": {"bg": "#e8edf5", "border": "#b7c1d1", "line": "#8a6041", "marker": "#d8ad78"},
    },
    "dark": {
        "bg": "#171e2a",
        "border": "#4a5669",
        "icon_bg": "#252e3d",
        "title": "#f1f3f6",
        "description": "#c0c8d6",
        "tag_text": "#e8edf5",
        "tag_fills": ("#32435b", "#41405a", "#394d49"),
        "graph": {"bg": "#252e3d", "border": "#4a5669", "line": "#d8ad78", "marker": "#d8ad78"},
    },
}


def _text(x, y, value, color, size, weight=400, family="system-ui,sans-serif"):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="{family}" font-size="{size}" font-weight="{weight}">{escape(value)}</text>'


def _icon(project, theme, mobile):
    if mobile:
        box = '<rect x="12" y="12" width="31" height="31" rx="6" fill="{}"/>'.format(theme["icon_bg"])
        position = "17.0 17.0"
    else:
        box = '<rect x="20" y="14" width="35" height="35" rx="6" fill="{}"/>'.format(theme["icon_bg"])
        position = "27.0 21.0"
    color = project["accent"] if theme is THEMES["dark"] else "#445d80"
    return [
        box,
        f'<g transform="translate({position}) scale(.875)" stroke="{color}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" fill="none"><path d="{project["icon"]}"/></g>',
    ]


def _tags(project, theme, mobile):
    if project["wide"] and mobile:
        widths = [SCRYX_MOBILE_TAG_WIDTHS[label] for label in project["tags"]]
        start, y, text_y, size = 12, 121, 132.7, 9.8
        rows = [project["tags"]]
    elif project["wide"]:
        widths = [TAG_WIDTHS[label][0] for label in project["tags"]]
        start, y, text_y, size = 20, 123, 134.7, 10
        rows = [project["tags"]]
    elif mobile:
        widths = [TAG_WIDTHS[label][1] for label in project["tags"]]
        start, y, text_y, size = 12, 113, 124.7, 11.3
        rows = [project["tags"][:2], project["tags"][2:]]
    else:
        widths = [TAG_WIDTHS[label][0] for label in project["tags"]]
        start, y, text_y, size = 20, 97, 108.7, 10
        rows = [project["tags"]]

    pieces = []
    tag_index = 0
    for row_index, row in enumerate(rows):
        x = start
        row_y = y + row_index * 22
        row_text_y = text_y + row_index * 22
        for label in row:
            width = widths[tag_index]
            fill = theme["tag_fills"][tag_index % len(theme["tag_fills"])]
            pieces.append(f'<rect x="{x}" y="{row_y}" width="{width}" height="17" rx="4" fill="{fill}"/><text x="{x + 7}" y="{row_text_y}" fill="{theme["tag_text"]}" font-family="ui-monospace,Menlo,monospace" font-size="{size}" font-weight="550">{escape(label)}</text>')
            x += width + 5
            tag_index += 1
    return "".join(pieces)


def _graph(theme, x, y, width, height):
    graph = theme["graph"]
    return [
        f'<svg x="{x}" y="{y}" width="{width}" height="{height}" viewBox="0 0 211 142">',
        f'<rect x="1" y="1" width="209" height="140" rx="6" fill="{graph["bg"]}" stroke="{graph["border"]}"/>',
        f'<path d="M2 22h207M20 111h171m-171-23h171m-171-23h171m-171-23h171M41 37v83m37-83v83m37-83v83m37-83v83m37-83v83" stroke="{graph["border"]}" opacity=".66"/>',
        f'<path d="M20 91h19l13-10 15 15 19-25 16 8 13-27 17 45 15-17 13 3 15-12h14" fill="none" stroke="{graph["line"]}" stroke-width="2"/>',
        f'<path d="M115 33v91" stroke="{graph["marker"]}" opacity=".55" stroke-dasharray="3 4"/><circle cx="115" cy="52" r="3" fill="{graph["marker"]}"/>',
        f'<rect x="11" y="10" width="4" height="4" rx="1" fill="{graph["marker"]}" opacity="1.0"/>',
        f'<rect x="20" y="10" width="4" height="4" rx="1" fill="{graph["marker"]}" opacity="0.78"/>',
        f'<rect x="29" y="10" width="4" height="4" rx="1" fill="{graph["marker"]}" opacity="0.56"/>',
        "</svg>",
    ]


def render_card(project, theme_name, mobile):
    theme = THEMES[theme_name]
    dark = theme_name == "dark"
    accent = project["accent"]
    eyebrow_color = accent if dark else "#4b5369"
    arrow_color = accent if dark else "#4b5369"
    wide = project["wide"]

    if mobile and wide:
        width, height = 360, 178
        title_x, title_y, title_size, title_weight = 54, 41, 26, 750
        label_x, label_y, label_size, label_weight = 12, 66, 10, 700
        label_family = "ui-monospace,Menlo,monospace"
        description_x, description_y, description_size = 12, 88, 13.2
        arrow_x, arrow_y = 336, 160
        graph = _graph(theme, 250, 61, 91, 58)
    elif mobile:
        width, height = 165, 190
        title_x, title_y, title_size, title_weight = 12, 65, 16, 740
        label_x, label_y, label_size, label_weight = 48, 30, 9.3, 630
        label_family = "system-ui,sans-serif"
        description_x, description_y, description_size = 12, 86, 14
        arrow_x, arrow_y = 141, 172
        graph = []
    elif wide:
        width, height = 780, 192
        title_x, title_y, title_size, title_weight = 66, 43, 36, 750
        label_x, label_y, label_size, label_weight = 20, 68, 10, 700
        label_family = "ui-monospace,Menlo,monospace"
        description_x, description_y, description_size = 20, 90, 15
        arrow_x, arrow_y = 752, 174
        graph = _graph(theme, 542, 24, 211, 142)
    else:
        width, height = 360, 150
        title_x, title_y, title_size, title_weight = 66, 38, 21, 740
        label_x, label_y, label_size, label_weight = 66, 55, 10.5, 650
        label_family = "system-ui,sans-serif"
        description_x, description_y, description_size = 20, 82, 14
        arrow_x, arrow_y = 332, 132
        graph = []

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="9" fill="{theme["bg"]}" stroke="{theme["border"]}"/>',
        f'<path d="M12 1h{52 if not mobile else 34}" stroke="{accent}" stroke-width="2"/>',
    ]
    lines += _icon(project, theme, mobile)
    title = _text(title_x, title_y, project["name"], theme["title"], title_size, title_weight)
    label = _text(label_x, label_y, project["label"], eyebrow_color, label_size, label_weight, label_family)
    lines += [label, title] if mobile and not wide else [title, label]
    for index, line in enumerate(project["mobile"] if mobile else project["desktop"]):
        lines.append(_text(description_x, description_y + index * (17 if wide else 16), line, theme["description"], description_size))
    lines.append(_tags(project, theme, mobile))
    lines += graph
    lines.append(f'<path d="M{arrow_x} {arrow_y}l7-7m-7 0h7v7" fill="none" stroke="{arrow_color}" stroke-width="1.2"/>')
    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def render_cards():
    cards = {}
    for project in PROJECTS:
        for theme in THEMES:
            for mobile in (False, True):
                suffix = "-mobile" if mobile else ""
                cards[f'{project["slug"]}-{theme}{suffix}.svg'] = render_card(project, theme, mobile)
    return cards


def main():
    CARDS_DIR.mkdir(parents=True, exist_ok=True)
    for name, content in render_cards().items():
        (CARDS_DIR / name).write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
