import html
import json
import os
import re
import urllib.request
from datetime import datetime, timezone, timedelta

USER = os.environ.get("GITHUB_USER", "christopherohit")
TOKEN = os.environ.get("GITHUB_TOKEN", "")

LANG_COLORS = {
    "Python": "#3572A5",
    "Jupyter Notebook": "#DA5B0B",
    "C#": "#178600",
    "JavaScript": "#f1e05a",
    "Ruby": "#701516",
    "HTML": "#e34c26",
    "Java": "#b07219",
    "MDX": "#fcb32c",
    "Astro": "#ff5a03",
}


def api_get(url: str):
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "christopherohit-profile-updater")
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_all_repos():
    repos = []
    page = 1
    while True:
        batch = api_get(
            f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner&sort=updated&page={page}"
        )
        if not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return repos


def build_svg(user_info: dict, repos: list) -> str:
    source_repos = [r for r in repos if not r.get("fork")]
    total_stars = sum(r.get("stargazers_count", 0) for r in repos)
    total_forks = sum(r.get("forks_count", 0) for r in repos)
    public_repos = user_info.get("public_repos", len(repos))
    followers = user_info.get("followers", 0)

    lang_counts = {}
    for r in source_repos:
        lang = r.get("language")
        if lang:
            lang_counts[lang] = lang_counts.get(lang, 0) + 1
    top_langs = sorted(lang_counts.items(), key=lambda x: x[1], reverse=True)[:5]
    total_lang_repos = sum(c for _, c in top_langs) or 1

    bar_x = 24
    bar_w = 500
    bar_segments = []
    legend_items = []
    cur_x = float(bar_x)
    for idx, (lang, count) in enumerate(top_langs):
        pct = count / total_lang_repos
        seg_w = (bar_w - (cur_x - bar_x)) if idx == len(top_langs) - 1 else round(bar_w * pct, 2)
        color = LANG_COLORS.get(lang, "#8b949e")
        bar_segments.append(
            f'<rect x="{cur_x:.2f}" y="118" width="{max(seg_w, 2):.2f}" height="8" fill="{color}" />'
        )
        cur_x += seg_w
        lx = 24 + (idx % 3) * 172
        ly = 146 + (idx // 3) * 20
        legend_items.append(
            f'<circle cx="{lx + 5}" cy="{ly - 4}" r="4.5" fill="{color}" />'
            f'<text x="{lx + 15}" y="{ly}" fill="#adbac7" font-size="11.5" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">'
            f'{html.escape(lang)} ({round(pct * 100)}%)</text>'
        )

    ict = timezone(timedelta(hours=7))
    updated_str = datetime.now(ict).strftime("%Y-%m-%d %H:%M ICT")

    return f"""<svg width="548" height="190" viewBox="0 0 548 190" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="GitHub Overview for {html.escape(USER)}">
  <rect x="0.5" y="0.5" width="547" height="189" rx="10" fill="#22272e" stroke="#444c56"/>
  <text x="24" y="34" fill="#539bf5" font-size="15" font-weight="600" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">{html.escape(USER)} · GitHub Overview</text>
  <text x="524" y="34" fill="#768390" font-size="11" text-anchor="end" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">Synced {updated_str}</text>

  <text x="24" y="66" fill="#cdd9e5" font-size="18" font-weight="700" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">{public_repos}</text>
  <text x="24" y="83" fill="#768390" font-size="11.5" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">Public Repos</text>

  <text x="155" y="66" fill="#cdd9e5" font-size="18" font-weight="700" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">{total_stars}</text>
  <text x="155" y="83" fill="#768390" font-size="11.5" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">Total Stars</text>

  <text x="285" y="66" fill="#cdd9e5" font-size="18" font-weight="700" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">{total_forks}</text>
  <text x="285" y="83" fill="#768390" font-size="11.5" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">Total Forks</text>

  <text x="415" y="66" fill="#cdd9e5" font-size="18" font-weight="700" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">{followers}</text>
  <text x="415" y="83" fill="#768390" font-size="11.5" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">Followers</text>

  <text x="24" y="108" fill="#768390" font-size="11.5" font-weight="600" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">Primary Languages (Source Repos)</text>
  <clipPath id="bar-clip"><rect x="24" y="118" width="500" height="8" rx="4"/></clipPath>
  <g clip-path="url(#bar-clip)">
    {"".join(bar_segments)}
  </g>
  {"".join(legend_items)}
</svg>
"""


def update_readme(repos: list):
    recent = [
        r for r in repos
        if not r.get("fork") and r.get("name") != USER and r.get("description")
    ][:5]
    lines = ["<!-- RECENT_REPOS_START -->"]
    for r in recent:
        name = r["name"]
        url = r["html_url"]
        desc = r["description"].strip()
        stars = r.get("stargazers_count", 0)
        star_txt = f" ({stars}★)" if stars > 0 else ""
        lines.append(f"- [**{name}**]({url}){star_txt} — {desc}")
    lines.append("<!-- RECENT_REPOS_END -->")
    block = "\n".join(lines)

    with open("README.md", "r", encoding="utf-8") as f:
        content = f.read()

    new_content = re.sub(
        r"<!-- RECENT_REPOS_START -->.*?<!-- RECENT_REPOS_END -->",
        block,
        content,
        flags=re.DOTALL,
    )
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(new_content)


def main():
    user_info = api_get(f"https://api.github.com/users/{USER}")
    repos = fetch_all_repos()
    os.makedirs("assets", exist_ok=True)
    with open("assets/profile-overview.svg", "w", encoding="utf-8") as f:
        f.write(build_svg(user_info, repos))
    update_readme(repos)


if __name__ == "__main__":
    main()
