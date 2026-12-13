import html
import json
import os
import re
import urllib.request
from datetime import datetime, timedelta, timezone

USER = os.environ.get("GITHUB_USER", "christopherohit")
TOKEN = os.environ.get("GITHUB_TOKEN", "")

LANG_COLORS = {
    "Python": "#3572A5",
    "Jupyter Notebook": "#DA5B0B",
    "C#": "#178600",
    "JavaScript": "#f1e05a",
    "TypeScript": "#3178c6",
    "Ruby": "#701516",
    "HTML": "#e34c26",
    "CSS": "#563d7c",
    "Java": "#b07219",
    "C++": "#f34b7d",
    "C": "#555555",
    "Shell": "#89e051",
    "MDX": "#fcb32c",
    "Astro": "#ff5a03",
    "Vue": "#41b883",
    "Go": "#00ADD8",
    "Rust": "#dea584",
    "TeX": "#3D6117",
}

THEMES = {
    "light": {
        "bg": "#FAF8F5",
        "border": "#E3DED5",
        "rule": "#E8E3DA",
        "accent": "#B8432E",
        "ink_primary": "#1B1917",
        "ink_secondary": "#44403C",
        "ink_muted": "#78716C",
        "bar_track": "#EAE5DC",
        "dot_stroke": "#1B1917",
        "dot_stroke_opacity": "0.14",
    },
    "dark": {
        "bg": "#161B22",
        "border": "#30363D",
        "rule": "#262C36",
        "accent": "#E06C54",
        "ink_primary": "#E6EDF3",
        "ink_secondary": "#B1BAC4",
        "ink_muted": "#8B949E",
        "bar_track": "#21262D",
        "dot_stroke": "#FFFFFF",
        "dot_stroke_opacity": "0.12",
    },
}

SANS_FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO_FONT = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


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


def _compute_legend_positions(top_langs: list, start_x: float, max_width: float) -> list:
    if not top_langs:
        return []
    base_widths = [14 + len(lang) * 6.7 + 34 for lang, _ in top_langs]
    n = len(top_langs)
    gap = 26.0
    total = sum(base_widths) + gap * max(n - 1, 0)
    if total > max_width and n > 1:
        gap = max(12.0, (max_width - sum(base_widths)) / (n - 1))
    positions = []
    cur = start_x
    for width in base_widths:
        positions.append(cur)
        cur += width + gap
    return positions


def build_svg(
    user_info: dict,
    repos: list,
    theme: str = "dark",
    updated_str: str | None = None,
) -> str:
    t = THEMES.get(theme, THEMES["dark"])

    source_repos = [r for r in repos if not r.get("fork")]
    total_stars = sum(r.get("stargazers_count", 0) for r in repos)
    total_forks = sum(r.get("forks_count", 0) for r in repos)
    public_repos = user_info.get("public_repos", len(repos))
    followers = user_info.get("followers", 0)

    lang_counts: dict[str, int] = {}
    for r in source_repos:
        lang = r.get("language")
        if lang:
            lang_counts[lang] = lang_counts.get(lang, 0) + 1
    top_langs = sorted(lang_counts.items(), key=lambda x: x[1], reverse=True)[:5]
    total_lang_repos = sum(c for _, c in top_langs) or 1

    bar_x = 36.0
    bar_w = 768.0
    bar_y = 130
    bar_h = 7
    bar_segments = []
    legend_items = []
    legend_xs = _compute_legend_positions(top_langs, bar_x, bar_w)

    cur_x = bar_x
    for idx, (lang, count) in enumerate(top_langs):
        pct = count / total_lang_repos
        seg_w = (bar_w - (cur_x - bar_x)) if idx == len(top_langs) - 1 else round(bar_w * pct, 2)
        color = LANG_COLORS.get(lang, "#8b949e")
        bar_segments.append(
            f'    <rect x="{cur_x:.2f}" y="{bar_y}" width="{max(seg_w, 2):.2f}" height="{bar_h}" fill="{color}" />'
        )
        if idx > 0:
            bar_segments.append(
                f'    <line x1="{cur_x:.2f}" y1="{bar_y}" x2="{cur_x:.2f}" y2="{bar_y + bar_h}" stroke="{t["bg"]}" stroke-width="1.5" />'
            )
        cur_x += seg_w

        lx = legend_xs[idx]
        pct_str = f"{round(pct * 100)}%"
        legend_items.append(
            f'  <circle cx="{lx + 4:.1f}" cy="153" r="3.8" fill="{color}" stroke="{t["dot_stroke"]}" stroke-opacity="{t["dot_stroke_opacity"]}" stroke-width="0.75" />\n'
            f'  <text x="{lx + 13:.1f}" y="157" fill="{t["ink_secondary"]}" font-size="11.5" font-weight="500" font-family="{SANS_FONT}">'
            f'{html.escape(lang)}<tspan dx="5" fill="{t["ink_muted"]}" font-size="10.5" font-weight="400" font-family="{MONO_FONT}">{pct_str}</tspan></text>'
        )

    if updated_str is None:
        ict = timezone(timedelta(hours=7))
        updated_str = datetime.now(ict).strftime("%Y-%m-%d %H:%M ICT")

    clip_id = f"bar-clip-{theme}"
    header_label = f"GITHUB OVERVIEW · @{html.escape(USER.upper())}"
    source_note = "Top 5 · by repo count"

    metrics = [
        (36, public_repos, "Public Repositories"),
        (248, total_stars, "Total Stars"),
        (440, total_forks, "Total Forks"),
        (632, followers, "Followers"),
    ]
    metric_svg = "\n".join(
        f'  <text x="{mx}" y="74" fill="{t["ink_primary"]}" font-size="24" font-weight="700" font-family="{SANS_FONT}">{val:,}</text>\n'
        f'  <text x="{mx}" y="92" fill="{t["ink_muted"]}" font-size="11" font-family="{SANS_FONT}">{label}</text>'
        for mx, val, label in metrics
    )

    return f"""<svg width="840" height="176" viewBox="0 0 840 176" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="GitHub Overview for {html.escape(USER)}">
  <defs>
    <clipPath id="{clip_id}">
      <rect x="{int(bar_x)}" y="{bar_y}" width="{int(bar_w)}" height="{bar_h}" rx="3.5" />
    </clipPath>
  </defs>

  <rect x="0.5" y="0.5" width="839" height="175" rx="10" fill="{t["bg"]}" stroke="{t["border"]}" />

  <!-- Top editorial header -->
  <rect x="36" y="22.5" width="18" height="2" rx="1" fill="{t["accent"]}" />
  <text x="62" y="27" fill="{t["ink_muted"]}" font-size="10" font-weight="500" letter-spacing="1.3" font-family="{MONO_FONT}">{header_label}</text>
  <text x="804" y="27" fill="{t["ink_muted"]}" font-size="10" text-anchor="end" font-family="{MONO_FONT}">Synced {html.escape(updated_str)}</text>
  <line x1="36" y1="40" x2="804" y2="40" stroke="{t["rule"]}" stroke-width="1" />

  <!-- 4-column metric ledger -->
{metric_svg}
  <line x1="228" y1="53" x2="228" y2="93" stroke="{t["rule"]}" stroke-width="1" />
  <line x1="420" y1="53" x2="420" y2="93" stroke="{t["rule"]}" stroke-width="1" />
  <line x1="612" y1="53" x2="612" y2="93" stroke="{t["rule"]}" stroke-width="1" />
  <line x1="36" y1="104" x2="804" y2="104" stroke="{t["rule"]}" stroke-width="1" />

  <!-- Primary languages distribution -->
  <text x="36" y="121" fill="{t["ink_muted"]}" font-size="9.5" font-weight="500" letter-spacing="1.1" font-family="{MONO_FONT}">PRIMARY LANGUAGES · SOURCE REPOSITORIES</text>
  <text x="804" y="121" fill="{t["ink_muted"]}" font-size="9.5" text-anchor="end" font-family="{MONO_FONT}">{source_note}</text>
  <rect x="{int(bar_x)}" y="{bar_y}" width="{int(bar_w)}" height="{bar_h}" rx="3.5" fill="{t["bar_track"]}" />
  <g clip-path="url(#{clip_id})">
{chr(10).join(bar_segments)}
  </g>
{chr(10).join(legend_items)}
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
        lambda _: block,
        content,
        flags=re.DOTALL,
    )
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(new_content)


def write_overview_svgs(user_info: dict, repos: list, updated_str: str | None = None):
    os.makedirs("assets", exist_ok=True)
    light_svg = build_svg(user_info, repos, theme="light", updated_str=updated_str)
    dark_svg = build_svg(user_info, repos, theme="dark", updated_str=updated_str)

    with open("assets/profile-overview-light.svg", "w", encoding="utf-8") as f:
        f.write(light_svg)
    with open("assets/profile-overview-dark.svg", "w", encoding="utf-8") as f:
        f.write(dark_svg)
    # Keep legacy path updated for backwards compatibility
    with open("assets/profile-overview.svg", "w", encoding="utf-8") as f:
        f.write(dark_svg)


def main():
    user_info = api_get(f"https://api.github.com/users/{USER}")
    repos = fetch_all_repos()
    ict = timezone(timedelta(hours=7))
    updated_str = datetime.now(ict).strftime("%Y-%m-%d %H:%M ICT")
    write_overview_svgs(user_info, repos, updated_str=updated_str)
    update_readme(repos)


if __name__ == "__main__":
    main()
