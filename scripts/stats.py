"""Render the profile dashboard cards (SVG) from the GitHub GraphQL API.

Usage:
  GH_TOKEN=... python scripts/stats.py <login> <out_dir>
  python scripts/stats.py --mock <out_dir>        # sample data, for local preview

With a personal access token (scopes: repo, read:user) the numbers include
private repositories and private contributions. With the Actions GITHUB_TOKEN
only public data is visible.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import random
import sys
import urllib.request
from html import escape
from pathlib import Path

API = "https://api.github.com/graphql"

# ---------------------------------------------------------------- palette
BG = "#0f172a"        # slate-900, matches header
BORDER = "#1e293b"
TEXT = "#f1f5f9"
MUTED = "#94a3b8"
ACCENT = "#60a5fa"
HEAT = ["#1e293b", "#1e3a8a", "#1d4ed8", "#3b82f6", "#93c5fd"]
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"


# ---------------------------------------------------------------- data
def gql(token: str, query: str, variables: dict) -> dict:
    req = urllib.request.Request(
        API,
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-stats"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        body = json.load(r)
    if body.get("errors"):
        raise RuntimeError(json.dumps(body["errors"], indent=2))
    return body["data"]


USER_Q = """
query($login: String!) {
  user(login: $login) {
    id createdAt
    pullRequests { totalCount }
    issues { totalCount }
    repositoriesContributedTo(contributionTypes: [COMMIT, PULL_REQUEST, ISSUE, REPOSITORY]) { totalCount }
  }
}"""

REPOS_Q = """
query($login: String!, $uid: ID!, $after: String) {
  user(login: $login) {
    repositories(first: 50, after: $after,
                 ownerAffiliations: [OWNER, COLLABORATOR, ORGANIZATION_MEMBER]) {
      pageInfo { hasNextPage endCursor }
      nodes {
        isFork stargazerCount
        owner { login }
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
        defaultBranchRef { target { ... on Commit { history(author: {id: $uid}) { totalCount } } } }
      }
    }
  }
}"""

YEAR_Q = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      totalCommitContributions restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}"""


def fetch(token: str, login: str) -> dict:
    u = gql(token, USER_Q, {"login": login})["user"]

    repos, after = [], None
    while True:
        page = gql(token, REPOS_Q, {"login": login, "uid": u["id"], "after": after})
        conn = page["user"]["repositories"]
        repos += conn["nodes"]
        if not conn["pageInfo"]["hasNextPage"]:
            break
        after = conn["pageInfo"]["endCursor"]

    # Commits authored by the user on default branches, across every repo
    # they own or collaborate on (private ones too, with a PAT).
    history_commits = sum(
        ((r.get("defaultBranchRef") or {}).get("target") or {}).get("history", {}).get("totalCount", 0)
        for r in repos
    )

    langs: dict[str, list] = {}
    stars = 0
    owned = 0
    for r in repos:
        if r["owner"]["login"].lower() != login.lower():
            continue
        owned += 1
        stars += r["stargazerCount"]
        if r["isFork"]:
            continue
        for e in r["languages"]["edges"]:
            n = e["node"]["name"]
            langs.setdefault(n, [0, e["node"]["color"] or MUTED])[0] += e["size"]

    # contributionsCollection spans at most one year: walk year by year.
    now = dt.datetime.now(dt.timezone.utc)
    start = dt.datetime.fromisoformat(u["createdAt"].replace("Z", "+00:00"))
    collection_commits = 0
    cur = start
    while cur < now:
        nxt = min(cur + dt.timedelta(days=365), now)
        c = gql(token, YEAR_Q, {"login": login, "from": cur.isoformat(), "to": nxt.isoformat()})
        cc = c["user"]["contributionsCollection"]
        collection_commits += cc["totalCommitContributions"] + cc["restrictedContributionsCount"]
        cur = nxt

    last = gql(token, YEAR_Q, {"login": login,
                               "from": (now - dt.timedelta(days=364)).isoformat(),
                               "to": now.isoformat()})["user"]["contributionsCollection"]
    days = [d for w in last["contributionCalendar"]["weeks"] for d in w["contributionDays"]]

    return {
        "commits": max(history_commits, collection_commits),
        "contributions_year": last["contributionCalendar"]["totalContributions"],
        "prs": u["pullRequests"]["totalCount"],
        "issues": u["issues"]["totalCount"],
        "repos": owned,
        "contributed_to": u["repositoriesContributedTo"]["totalCount"],
        "stars": stars,
        "languages": langs,
        "days": days,
    }


def mock() -> dict:
    rnd = random.Random(7)
    today = dt.date.today()
    first = today - dt.timedelta(days=today.weekday() + 1 + 52 * 7)
    days = []
    d = first
    while d <= today:
        busy = rnd.random() < 0.62
        days.append({"date": d.isoformat(), "contributionCount": rnd.choice([1, 2, 3, 5, 8, 13, 22]) if busy else 0})
        d += dt.timedelta(days=1)
    return {
        "commits": 1284, "contributions_year": sum(x["contributionCount"] for x in days),
        "prs": 46, "issues": 19, "repos": 14, "contributed_to": 10, "stars": 12,
        "languages": {"Python": [910000, "#3572A5"], "TypeScript": [640000, "#3178c6"],
                      "Rust": [120000, "#dea584"], "CSS": [60000, "#563d7c"],
                      "Shell": [21000, "#89e051"], "Mako": [9000, "#7e858d"], "HTML": [4000, "#e34c26"]},
        "days": days,
    }


# ---------------------------------------------------------------- render helpers
def fmt(n: int) -> str:
    return f"{n:,}"


def frame(w: int, h: int, title: str, body: str, label: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">
<title>{escape(label)}</title>
<style>
  text {{ font-family: {SANS}; fill: {TEXT}; }}
  .title {{ font-size: 15px; font-weight: 600; }}
  .label {{ font-size: 13px; fill: {MUTED}; }}
  .num {{ font-family: {MONO}; font-size: 13px; font-weight: 600; font-variant-numeric: tabular-nums; }}
  .small {{ font-size: 11px; fill: {MUTED}; }}
</style>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="{BG}" stroke="{BORDER}"/>
<text x="24" y="36" class="title">{escape(title)}</text>
{body}
</svg>
"""


def card_stats(s: dict) -> str:
    rows = [
        ("Total commits", s["commits"]),
        ("Contributions, last 12 months", s["contributions_year"]),
        ("Pull requests", s["prs"]),
        ("Issues", s["issues"]),
        ("Repositories", s["repos"]),
        ("Contributed to other repos", s["contributed_to"]),
    ]
    w, top, step = 420, 66, 26
    out = []
    for i, (k, v) in enumerate(rows):
        y = top + i * step
        out.append(f'<text x="24" y="{y}" class="label">{escape(k)}</text>')
        out.append(f'<text x="{w - 24}" y="{y}" class="num" text-anchor="end">{fmt(v)}</text>')
        if i < len(rows) - 1:
            out.append(f'<line x1="24" x2="{w - 24}" y1="{y + 9}" y2="{y + 9}" stroke="{BORDER}"/>')
    h = top + (len(rows) - 1) * step + 28
    return frame(w, h, "GitHub activity", "\n".join(out),
                 f"GitHub activity: {fmt(s['commits'])} commits, {fmt(s['contributions_year'])} contributions in the last 12 months")


def card_languages(s: dict) -> str:
    items = sorted(s["languages"].items(), key=lambda kv: -kv[1][0])
    total = sum(v[0] for _, v in items) or 1
    top = items[:6]
    rest = sum(v[0] for _, v in items[6:])
    if rest:
        top.append(("Other", [rest, "#475569"]))

    w = 420
    bar_x, bar_y, bar_w, bar_h = 24, 54, w - 48, 8
    out = [f'<clipPath id="bar"><rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="4"/></clipPath>',
           '<g clip-path="url(#bar)">']
    x = float(bar_x)
    for name, (size, color) in top:
        seg = bar_w * size / total
        out.append(f'<rect x="{x:.2f}" y="{bar_y}" width="{seg + 0.5:.2f}" height="{bar_h}" fill="{color}"/>')
        x += seg
    out.append("</g>")

    col_w = (w - 48) / 2
    for i, (name, (size, color)) in enumerate(top):
        cx = 24 + (i % 2) * col_w
        cy = 92 + (i // 2) * 26
        pct = 100 * size / total
        out.append(f'<circle cx="{cx + 5}" cy="{cy - 4}" r="5" fill="{color}"/>')
        out.append(f'<text x="{cx + 18}" y="{cy}" class="label" style="fill:{TEXT}">{escape(name)}</text>')
        out.append(f'<text x="{cx + col_w - 16}" y="{cy}" class="num" text-anchor="end" style="fill:{MUTED};font-weight:400">{pct:.1f}%</text>')

    h = max(92 + ((len(top) + 1) // 2 - 1) * 26 + 28, 224)  # match stats card
    names = ", ".join(n for n, _ in top[:4])
    return frame(w, h, "Languages", "\n".join(out), f"Most used languages: {names}")


def streaks(days: list) -> tuple[int, int, int]:
    counts = [d["contributionCount"] for d in days]
    longest = run = 0
    for c in counts:
        run = run + 1 if c else 0
        longest = max(longest, run)
    current = 0
    i = len(counts) - 1
    if i >= 0 and counts[i] == 0:  # today not counted yet doesn't break the streak
        i -= 1
    while i >= 0 and counts[i]:
        current += 1
        i -= 1
    return current, longest, max(counts or [0])


def card_calendar(s: dict) -> str:
    days = s["days"]
    cell, gap = 12, 3
    step = cell + gap
    gx, gy = 56, 84
    w = gx + 53 * step - gap + 24
    nonzero = sorted(d["contributionCount"] for d in days if d["contributionCount"])

    def level(c: int) -> int:
        if not c:
            return 0
        if not nonzero:
            return 1
        q = [nonzero[int(len(nonzero) * p)] for p in (0.25, 0.5, 0.75)]
        return 1 + sum(c > t for t in q)

    out = []
    first = dt.date.fromisoformat(days[0]["date"])
    col0 = first - dt.timedelta(days=(first.weekday() + 1) % 7)  # Sunday-start weeks
    last_month = None
    for d in days:
        date = dt.date.fromisoformat(d["date"])
        col = (date - col0).days // 7
        row = (date.weekday() + 1) % 7
        x, y = gx + col * step, gy + row * step
        if row == 0 and date.month != last_month and date.day <= 7:
            out.append(f'<text x="{x}" y="{gy - 8}" class="small">{date.strftime("%b")}</text>')
            last_month = date.month
        c = d["contributionCount"]
        tip = f"{c} contribution{'s' if c != 1 else ''} on {date.strftime('%d %b %Y')}"
        out.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{HEAT[level(c)]}"><title>{tip}</title></rect>')
    for row, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        out.append(f'<text x="24" y="{gy + row * step + 9}" class="small">{name}</text>')

    cur, longest, best = streaks(days)
    stats = [("Current streak", f"{cur} day{'s' if cur != 1 else ''}"),
             ("Longest streak", f"{longest} day{'s' if longest != 1 else ''}"),
             ("Best day", fmt(best))]
    x = w - 24
    for k, v in reversed(stats):
        out.append(f'<text x="{x}" y="36" class="num" text-anchor="end">{v}</text>')
        vx = x - len(v) * 8 - 8
        out.append(f'<text x="{vx}" y="36" class="label" text-anchor="end">{k}</text>')
        x = vx - len(k) * 7 - 28

    by = gy + 7 * step + 18
    out.append(f'<text x="24" y="{by + 9}" class="small">{fmt(s["contributions_year"])} contributions in the last 12 months · updated {dt.date.today().strftime("%d %b %Y")}</text>')
    lx = w - 24 - 5 * step - 34
    out.append(f'<text x="{lx - 8}" y="{by + 9}" class="small" text-anchor="end">Less</text>')
    for i, col in enumerate(HEAT):
        out.append(f'<rect x="{lx + i * step}" y="{by}" width="{cell}" height="{cell}" rx="2" fill="{col}"/>')
    out.append(f'<text x="{lx + 5 * step + 4}" y="{by + 9}" class="small">More</text>')

    h = by + cell + 22
    return frame(w, h, "Contributions", "\n".join(out),
                 f"Contribution calendar: current streak {stats[0][1]}, longest streak {stats[1][1]}")


def main() -> None:
    args = sys.argv[1:]
    if args and args[0] == "--mock":
        data, out = mock(), Path(args[1])
    else:
        token = os.environ.get("GH_TOKEN")
        if not token:
            sys.exit("GH_TOKEN is not set")
        data, out = fetch(token, args[0]), Path(args[1])
    out.mkdir(parents=True, exist_ok=True)
    (out / "stats.svg").write_text(card_stats(data), encoding="utf-8")
    (out / "languages.svg").write_text(card_languages(data), encoding="utf-8")
    (out / "calendar.svg").write_text(card_calendar(data), encoding="utf-8")
    print(json.dumps({k: v for k, v in data.items() if k not in ("days", "languages")}))


if __name__ == "__main__":
    main()
