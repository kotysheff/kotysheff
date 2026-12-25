from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from html import escape
import json
import os
from pathlib import Path
import subprocess
from urllib.parse import urlencode

API = "https://api.github.com"
USER = "kotysheff"
STATS_DIR = Path(__file__).resolve().parents[1] / "assets/last-train/stats"


def get(path, params=None):
    url = API + path + ("?" + urlencode(params) if params else "")
    command = [
        "curl", "-fLsS", "--max-time", "20", "--retry", "4", "--retry-delay", "2",
        "-H", "Accept: application/vnd.github+json",
    ]
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        command += ["-H", f"Authorization: Bearer {token}"]
    command.append(url)
    result = subprocess.run(command, text=True, capture_output=True)
    if result.returncode:
        raise RuntimeError(f"GitHub API request failed ({path}): {result.stderr.strip()}")
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError as error:
        raise RuntimeError(f"GitHub API returned invalid JSON for {path}") from error


def collect(user, today):
    try:
        start = today.replace(year=today.year - 1)
    except ValueError:
        start = today.replace(year=today.year - 1, day=28)
    repos = []
    for page in range(1, 101):
        batch = get(f"/users/{user}/repos", {"type": "owner", "per_page": "100", "page": page})
        repos.extend(batch)
        if len(batch) < 100:
            break
    else:
        raise RuntimeError("Repository pagination limit exceeded")
    repos = [repo for repo in repos if not repo["fork"] and not repo["private"] and repo["name"] != user]
    assert repos

    def languages(repo):
        return repo["name"], get(f'/repos/{user}/{repo["name"]}/languages')

    with ThreadPoolExecutor(5) as pool:
        commit_query = pool.submit(
            get, "/search/commits",
            {"q": f"author:{user} is:public author-date:{start}..{today}", "per_page": "1"},
        )
        rows = dict(pool.map(languages, repos))
        commits = commit_query.result()
    if commits["incomplete_results"]:
        raise RuntimeError("GitHub returned incomplete commit results")
    data = {"date": today.isoformat(), "since": start.isoformat(), "languages": rows,
            "projects": len(repos), "stars": sum(r["stargazers_count"] for r in repos),
            "commits": commits["total_count"],
            "primary": {r["name"]: r["language"] for r in repos}}
    assert 0 < data["projects"] == len(data["languages"])
    return data


def write_stats(data, out_dir=STATS_DIR):
    out_dir = Path(out_dir)
    code = Counter()
    for repo_languages in data["languages"].values():
        code.update({language: size for language, size in repo_languages.items() if language != "HTML"})
    top = [(lang, 100 * size / sum(code.values())) for lang, size in code.most_common(3)]
    when = date.fromisoformat(data["date"]).strftime("%d.%m.%Y")

    def text(x, y, value, color, size=12, weight=450, align="start"):
        return f'<text x="{x}" y="{y}" text-anchor="{align}" fill="{color}" font-family="system-ui,sans-serif" font-size="{size}" font-weight="{weight}">{escape(str(value))}</text>'

    def svg(title, content, bg, border, accent, fg):
        return ('<svg xmlns="http://www.w3.org/2000/svg" width="344" height="164" viewBox="0 0 344 164">\n'
                f'<title>{escape(title)}</title>\n'
                f'<rect x="1" y="1" width="342" height="162" rx="9" fill="{bg}" stroke="{border}"/>\n'
                f'<path d="M14 1h48" stroke="{accent}" stroke-width="2"/>\n'
                + text(18, 30, title, fg, 17, 720) + "\n" + "\n".join(content) + "\n</svg>\n")

    for theme in ("dark", "light"):
        if theme == "dark":
            bg, border, fg, mute, well, accent = "#171e2a", "#4a5669", "#f1f3f6", "#c0c8d6", "#252e3d", "#d8ad78"
            bars = ("#84a9d8", "#b5a6d7", "#96b8aa")
        else:
            bg, border, fg, mute, well, accent = "#f8f9fc", "#b7c1d1", "#202a3a", "#43536a", "#e8edf5", "#8a6041"
            bars = ("#567cae", "#7768a6", "#48796b")
        lang = []
        for i, (name, percentage) in enumerate(top):
            y = 55 + i * 26
            lang.extend((text(18, y, name, fg, 12, 620), text(326, y, f"{percentage:.1f}".replace(".", ",") + "%", mute, 11, 550, "end"),
                         f'<rect x="18" y="{y + 5}" width="308" height="4" rx="2" fill="{well}"/>',
                         f'<rect x="18" y="{y + 5}" width="{max(3, percentage * 3.08):.1f}" height="4" rx="2" fill="{bars[i]}"/>'))
        lang.append(text(18, 144, "По объёму кода · без HTML-отчётов", mute, 10))
        overview = []
        for i, (label, value) in enumerate((("Публичные проекты", data["projects"]), ("Звёзды проектов", data["stars"]), ("Публичные коммиты за 12 месяцев", data["commits"]))):
            y = 57 + i * 25
            overview.extend((text(18, y, label, mute, 12), text(326, y, value, fg, 14, 700, "end"),
                             f'<path d="M18 {y + 7}h308" stroke="{well}"/>'))
        overview.append(text(18, 144, "Снимок на " + when, mute, 10))
        (out_dir / f"languages-{theme}.svg").write_text(svg("Языки в проектах", lang, bg, border, accent, fg))
        (out_dir / f"overview-{theme}.svg").write_text(svg("GitHub в цифрах", overview, bg, border, accent, fg))


def main():
    write_stats(collect(USER, date.today()))


if __name__ == "__main__":
    main()
