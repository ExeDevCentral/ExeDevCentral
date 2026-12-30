#!/usr/bin/env python3
"""Generate self-hosted GitHub Stats & Most Used Languages SVG cards (2D Blueprint CAD theme)."""
import html
import json
import math
import os
import subprocess
import sys
import urllib.request

USERNAME = os.environ.get("GITHUB_USER", "ExeDevCentral")
OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")


def get_token() -> str:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        return token.strip()
    try:
        return subprocess.check_output(["gh", "auth", "token"], text=True).strip()
    except Exception as exc:
        raise RuntimeError("Missing GITHUB_TOKEN / gh auth token") from exc


def graphql(token: str, query: str, variables: dict | None = None) -> dict:
    payload = json.dumps({"query": query, "variables": variables or {}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "ExeDevCentral-Stats-Generator",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "errors" in data:
        raise RuntimeError(f"GraphQL error: {data['errors']}")
    return data["data"]


def fetch_stats(token: str, login: str) -> dict:
    base_q = """
    query($login: String!) {
      user(login: $login) {
        followers { totalCount }
        contributionsCollection {
          contributionYears
        }
      }
    }
    """
    base = graphql(token, base_q, {"login": login})["user"]
    years = base["contributionsCollection"]["contributionYears"]
    followers = base["followers"]["totalCount"]

    total_commits = 0
    total_prs = 0
    total_issues = 0
    total_contribs = 0

    year_q = """
    query($login: String!, $from: DateTime!, $to: DateTime!) {
      user(login: $login) {
        contributionsCollection(from: $from, to: $to) {
          totalCommitContributions
          totalPullRequestContributions
          totalIssueContributions
          restrictedContributionsCount
          contributionCalendar { totalContributions }
        }
      }
    }
    """
    for yr in years:
        ydata = graphql(
            token,
            year_q,
            {
                "login": login,
                "from": f"{yr}-01-01T00:00:00Z",
                "to": f"{yr}-12-31T23:59:59Z",
            },
        )["user"]["contributionsCollection"]
        total_commits += ydata["totalCommitContributions"] + ydata["restrictedContributionsCount"]
        total_prs += ydata["totalPullRequestContributions"]
        total_issues += ydata["totalIssueContributions"]
        total_contribs += ydata["contributionCalendar"]["totalContributions"]

    # Paginate owned non-fork repositories
    repos_q = """
    query($login: String!, $after: String) {
      user(login: $login) {
        repositories(first: 100, after: $after, ownerAffiliations: OWNER, isFork: false) {
          totalCount
          pageInfo { hasNextPage endCursor }
          nodes {
            stargazerCount
            forkCount
            languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
              edges {
                size
                node { name color }
              }
            }
          }
        }
      }
    }
    """
    total_stars = 0
    total_repos = 0
    lang_totals: dict[str, dict] = {}
    after = None

    while True:
        rdata = graphql(token, repos_q, {"login": login, "after": after})["user"]["repositories"]
        total_repos = rdata["totalCount"]
        for repo in rdata["nodes"]:
            total_stars += repo["stargazerCount"]
            for edge in repo["languages"]["edges"]:
                name = edge["node"]["name"]
                color = edge["node"]["color"] or "#a9fef7"
                size = edge["size"]
                if name not in lang_totals:
                    lang_totals[name] = {"size": 0, "color": color}
                lang_totals[name]["size"] += size
        if not rdata["pageInfo"]["hasNextPage"]:
            break
        after = rdata["pageInfo"]["endCursor"]

    return {
        "login": login,
        "stars": total_stars,
        "commits": total_commits,
        "contributions": total_contribs,
        "prs": total_prs,
        "issues": total_issues,
        "repos": total_repos,
        "followers": followers,
        "languages": lang_totals,
    }


def compute_rank(stats: dict) -> tuple[str, float]:
    score = (
        stats["commits"] * 0.45
        + stats["stars"] * 4.0
        + stats["prs"] * 3.0
        + stats["issues"] * 1.5
        + stats["followers"] * 1.2
        + stats["repos"] * 2.0
    )
    if score >= 1500:
        return "S", 0.92
    if score >= 900:
        return "A+", 0.85
    if score >= 500:
        return "A", 0.78
    if score >= 250:
        return "B+", 0.68
    return "B", 0.55


def render_stats_svg(stats: dict) -> str:
    rank, pct = compute_rank(stats)
    r = 40
    circ = 2 * math.pi * r
    dash_offset = circ * (1.0 - pct)

    rows = [
        ("Total Stars", f"{stats['stars']:,}", "M8 .25a.75.75 0 01.673.418l1.882 3.815 4.21.612a.75.75 0 01.416 1.279l-3.046 2.97.719 4.192a.75.75 0 01-1.088.791L8 12.347l-3.766 1.98a.75.75 0 01-1.088-.79l.72-4.194L.818 6.374a.75.75 0 01.416-1.28l4.21-.611L7.327.668A.75.75 0 018 .25z"),
        ("Total Commits", f"{stats['commits']:,}", "M10.5 7.75a2.5 2.5 0 11-5 0 2.5 2.5 0 015 0zm1.43.75a4.002 4.002 0 01-7.86 0H.75a.75.75 0 110-1.5h3.32a4.001 4.001 0 017.86 0h3.32a.75.75 0 110 1.5h-3.32z"),
        ("Total PRs", f"{stats['prs']:,}", "M7.177 3.073L9.573.677A.25.25 0 0110 .854v4.792a.25.25 0 01-.427.177L7.177 3.427a.25.25 0 010-.354zM3.75 2.5a.75.75 0 100 1.5.75.75 0 000-1.5zm-2.25.75a2.25 2.25 0 113 2.122v5.256a2.251 2.251 0 11-1.5 0V5.372A2.25 2.25 0 011.5 3.25zM11 2.5h-1V4h1a1 1 0 011 1v5.628a2.251 2.251 0 101.5 0V5A2.5 2.5 0 0011 2.5zm1 10.25a.75.75 0 111.5 0 .75.75 0 01-1.5 0zM3.75 12a.75.75 0 100 1.5.75.75 0 000-1.5z"),
        ("Repositories", f"{stats['repos']:,}", "M2 2.5A2.5 2.5 0 014.5 0h8.75a.75.75 0 01.75.75v12.5a.75.75 0 01-.75.75h-2.5a.75.75 0 110-1.5h1.75v-2h-8a1 1 0 00-.714 1.7.75.75 0 01-1.072 1.05A2.495 2.495 0 012 11.5v-9zm10.5-1V9h-8c-.356 0-.694.074-1 .208V2.5a1 1 0 011-1h8z"),
        ("Followers", f"{stats['followers']:,}", "M5.5 3.5a2 2 0 100 4 2 2 0 000-4zM2 5.5a3.5 3.5 0 115.898 2.549 5.507 5.507 0 013.034 4.084.75.75 0 11-1.482.235 4.001 4.001 0 00-7.9 0 .75.75 0 01-1.482-.236A5.507 5.507 0 013.102 8.05 3.49 3.49 0 012 5.5zM11 4a.75.75 0 100 1.5 1.5 1.5 0 01.666 2.844.75.75 0 00-.416.672v.352a.75.75 0 00.574.73c1.2.289 2.162 1.2 2.522 2.372a.75.75 0 101.434-.44 5.01 5.01 0 00-2.56-3.012A3 3 0 0011 4z"),
    ]

    row_svg = []
    for idx, (label, val, path_d) in enumerate(rows):
        y = 66 + idx * 24
        row_svg.append(
            f'<g transform="translate(24, {y})">'
            f'<svg x="0" y="-11" width="14" height="14" viewBox="0 0 16 16" fill="#38BDF8">'
            f'<path fill-rule="evenodd" d="{path_d}"/></svg>'
            f'<text x="22" y="0" class="stat-label">{html.escape(label)}</text>'
            f'<text x="222" y="0" text-anchor="end" class="stat-val">{html.escape(val)}</text>'
            f'</g>'
        )

    title = html.escape(f"TELEMETRY // {stats['login']}")
    return f"""<svg width="450" height="200" viewBox="0 0 450 200" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="statsTitle">
  <title id="statsTitle">{title}</title>
  <defs>
    <pattern id="stGrid" width="16" height="16" patternUnits="userSpaceOnUse">
      <path d="M 16 0 L 0 0 0 16" fill="none" stroke="#10223A" stroke-width="0.6"/>
    </pattern>
  </defs>
  <style>
    .header {{ font: 600 10.5px 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #38BDF8; letter-spacing: 0.6px; }}
    .meta {{ font: 400 8.5px 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #64748B; }}
    .stat-label {{ font: 400 11.5px 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #94A3B8; }}
    .stat-val {{ font: 600 12px 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #E2E8F0; }}
    .rank-text {{ font: 700 22px 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #34D399; }}
    .rank-sub {{ font: 600 8.5px 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #64748B; letter-spacing: 0.8px; }}
  </style>
  <rect x="0.5" y="0.5" rx="6" width="449" height="199" fill="#060D1A" stroke="#1E3A5F"/>
  <rect x="1" y="1" rx="5.5" width="448" height="198" fill="url(#stGrid)"/>
  <rect x="10" y="10" width="430" height="180" fill="none" stroke="#1E3A5F" stroke-width="0.9"/>
  <g stroke="#38BDF8" stroke-width="0.8" stroke-opacity="0.7">
    <path d="M 6 10 H 14 M 10 6 V 14"/>
    <path d="M 436 10 H 444 M 440 6 V 14"/>
    <path d="M 6 190 H 14 M 10 186 V 194"/>
    <path d="M 436 190 H 444 M 440 186 V 194"/>
  </g>
  <text x="24" y="30" class="header">{title}</text>
  <text x="426" y="30" text-anchor="end" class="meta">DWG: EXE-04A</text>
  <line x1="24" y1="39" x2="426" y2="39" stroke="#1E3A5F" stroke-width="0.8"/>
  {''.join(row_svg)}
  <g transform="translate(352, 112)">
    <circle cx="0" cy="0" r="{r}" fill="#081326" stroke="#1E3A5F" stroke-width="1"/>
    <circle cx="0" cy="0" r="{r - 5}" fill="none" stroke="#34D399" stroke-opacity="0.18" stroke-width="5"/>
    <circle cx="0" cy="0" r="{r - 5}" fill="none" stroke="#34D399" stroke-width="5"
            stroke-linecap="round" stroke-dasharray="{2 * math.pi * (r - 5):.2f}" stroke-dashoffset="{2 * math.pi * (r - 5) * (1.0 - pct):.2f}"
            transform="rotate(-90)"/>
    <text x="0" y="7" text-anchor="middle" class="rank-text">{rank}</text>
    <text x="0" y="55" text-anchor="middle" class="rank-sub">ACTIVITY</text>
  </g>
</svg>
"""


def render_langs_svg(stats: dict) -> str:
    langs = stats["languages"]
    sorted_langs = sorted(langs.items(), key=lambda kv: kv[1]["size"], reverse=True)[:8]
    total_size = sum(item[1]["size"] for item in sorted_langs) or 1

    bar_width = 352.0
    bar_x = 24.0
    bar_svg = []
    cur_x = bar_x
    for idx, (name, info) in enumerate(sorted_langs):
        w = (info["size"] / total_size) * bar_width
        if idx == len(sorted_langs) - 1:
            w = max(1.0, (bar_x + bar_width) - cur_x)
        bar_svg.append(
            f'<rect x="{cur_x:.2f}" y="0" width="{w:.2f}" height="8" fill="{html.escape(info["color"])}"/>'
        )
        cur_x += w

    items_svg = []
    for idx, (name, info) in enumerate(sorted_langs):
        col = idx % 2
        row = idx // 2
        x = 24 + col * 182
        y = 92 + row * 24
        pct = (info["size"] / total_size) * 100.0
        items_svg.append(
            f'<g transform="translate({x}, {y})">'
            f'<rect x="0" y="-8" width="8" height="8" fill="{html.escape(info["color"])}"/>'
            f'<text x="15" y="0" class="lang-name">{html.escape(name)} '
            f'<tspan class="lang-pct">{pct:.1f}%</tspan></text>'
            f'</g>'
        )

    return f"""<svg width="400" height="200" viewBox="0 0 400 200" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="langsTitle">
  <title id="langsTitle">Most Used Languages</title>
  <defs>
    <pattern id="lgGrid" width="16" height="16" patternUnits="userSpaceOnUse">
      <path d="M 16 0 L 0 0 0 16" fill="none" stroke="#10223A" stroke-width="0.6"/>
    </pattern>
    <clipPath id="barClip">
      <rect x="24" y="0" width="352" height="8" rx="2"/>
    </clipPath>
  </defs>
  <style>
    .header {{ font: 600 10.5px 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #38BDF8; letter-spacing: 0.6px; }}
    .meta {{ font: 400 8.5px 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #64748B; }}
    .lang-name {{ font: 500 11px 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #E2E8F0; }}
    .lang-pct {{ font: 400 10.5px 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #38BDF8; }}
  </style>
  <rect x="0.5" y="0.5" rx="6" width="399" height="199" fill="#060D1A" stroke="#1E3A5F"/>
  <rect x="1" y="1" rx="5.5" width="398" height="198" fill="url(#lgGrid)"/>
  <rect x="10" y="10" width="380" height="180" fill="none" stroke="#1E3A5F" stroke-width="0.9"/>
  <g stroke="#38BDF8" stroke-width="0.8" stroke-opacity="0.7">
    <path d="M 6 10 H 14 M 10 6 V 14"/>
    <path d="M 386 10 H 394 M 390 6 V 14"/>
    <path d="M 6 190 H 14 M 10 186 V 194"/>
    <path d="M 386 190 H 394 M 390 186 V 194"/>
  </g>
  <text x="24" y="30" class="header">LANGUAGE DISTRIBUTION</text>
  <text x="376" y="30" text-anchor="end" class="meta">DWG: EXE-04B</text>
  <line x1="24" y1="39" x2="376" y2="39" stroke="#1E3A5F" stroke-width="0.8"/>
  <g transform="translate(0, 54)" clip-path="url(#barClip)">
    {''.join(bar_svg)}
  </g>
  {''.join(items_svg)}
</svg>
"""


def main() -> int:
    token = get_token()
    stats = fetch_stats(token, USERNAME)
    os.makedirs(OUT_DIR, exist_ok=True)
    stats_path = os.path.join(OUT_DIR, "github-stats.svg")
    langs_path = os.path.join(OUT_DIR, "top-langs.svg")
    with open(stats_path, "w", encoding="utf-8") as f:
        f.write(render_stats_svg(stats))
    with open(langs_path, "w", encoding="utf-8") as f:
        f.write(render_langs_svg(stats))
    print(f"Generated {stats_path} and {langs_path}: {json.dumps({k: v for k, v in stats.items() if k != 'languages'})}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
