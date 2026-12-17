#!/usr/bin/env python3
"""Regenerate _data/repos.json for the repository carousel on the home page.

"Built by us": the highlighted repositories in the `built` list of scripts/repos_config.yml, in that order.
"Contributing": repositories owned by others in which `user` has at least `min_merged_prs`
merged pull requests (GitHub search API), plus the `contributing` list in the config.

Run:       GITHUB_TOKEN=$(gh auth token) python scripts/update_repos.py   (then commit _data/repos.json)
In CI:     .github/workflows/update-repos.yml runs this every Monday and when this script or its config changes.
Requires:  Python 3.9+ and PyYAML. The search API needs a token; any GitHub token with public read access works.
"""
from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from datetime import date, timedelta
from itertools import zip_longest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "scripts" / "repos_config.yml"
OUT = ROOT / "_data" / "repos.json"
API = "https://api.github.com"
TOKEN = os.environ.get("GITHUB_TOKEN", "")


def get(path: str, params: dict | None = None):
    """GET a GitHub REST endpoint. Returns parsed JSON, or None on 404. Retries on rate limits."""
    url = f"{API}{path}" + (f"?{urllib.parse.urlencode(params)}" if params else "")
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28",
               "User-Agent": "match-lab-website"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as err:
            if err.code == 404:
                return None
            if err.code in (403, 429) and attempt < 4:
                time.sleep(int(err.headers.get("Retry-After") or 60))
                continue
            raise


def search_page(query: str, page: int) -> dict:
    time.sleep(2.2)  # search API limit: 30 requests per minute
    return get("/search/issues", {"q": query, "per_page": 100, "page": page}) or {}


def merged_pr_counts(user: str) -> Counter:
    """Count merged PRs by `user` per repository owned by others (lower-case owner/repo).

    The search API returns at most 1000 results per query, so a merge-date range with more
    results is split in half until every part fits.
    """
    counts: Counter = Counter()
    base = f"author:{user} type:pr is:merged -user:{user}"

    def search(start: date, end: date) -> None:
        query = f"{base} merged:{start.isoformat()}..{end.isoformat()}"
        res = search_page(query, 1)
        total = res.get("total_count", 0)
        if total > 1000 and start < end:
            mid = start + (end - start) // 2
            search(start, mid)
            search(mid + timedelta(days=1), end)
            return
        if total > 1000:
            print(f"warning: {total} merged PRs on {start}; counts for that day cover 1000", file=sys.stderr)
        items, page = res.get("items", []), 1
        while True:
            counts.update(i["repository_url"].split("/repos/", 1)[1].lower() for i in items)
            if len(items) < 100 or page == 10:
                return
            page += 1
            items = search_page(query, page).get("items", [])

    search(date(2008, 1, 1), date.today() + timedelta(days=1))
    return counts


def entry(repo: dict, role: str, merged: int, descriptions: dict) -> dict:
    return {
        "name": repo["name"],
        "owner": repo["owner"]["login"],
        "url": repo["html_url"],
        "description": (descriptions.get(repo["full_name"].lower()) or repo.get("description") or "").strip(),
        "language": repo.get("language") or "",
        "role": role,
        "merged_prs": merged,
        "stars": repo.get("stargazers_count", 0),  # used for sorting only, not written
    }


def main() -> None:
    cfg = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    user = cfg["user"]
    exclude = {name.lower() for name in cfg.get("exclude") or []}
    descriptions = {k.lower(): v for k, v in (cfg.get("descriptions") or {}).items()}
    min_merged = int(cfg.get("min_merged_prs", 1))

    merged = merged_pr_counts(user)

    # Highlighted repositories we build (config order), then upstream repositories (most merged PRs first).
    built_names = [name.lower() for name in cfg.get("built") or []]
    contrib_names = [name.lower() for name in cfg.get("contributing") or []]
    contrib_names += [name for name, count in merged.most_common() if count >= min_merged]
    built, contrib, seen = [], [], set()
    for names, role, target in ((built_names, "built", built), (contrib_names, "contributing", contrib)):
        for name in names:
            if name in seen or name in exclude:
                continue
            seen.add(name)
            repo = get(f"/repos/{name}")
            if not repo or repo.get("private"):
                print(f"skipped {name}: not found or private", file=sys.stderr)
                continue
            target.append(entry(repo, role, merged.get(name, 0), descriptions))
    contrib.sort(key=lambda e: (-e["merged_prs"], -e["stars"], e["name"].lower()))

    # Alternate built and contributed repositories so both kinds appear early in the carousel.
    items = [e for pair in zip_longest(built, contrib) for e in pair if e]
    for e in items:
        e.pop("stars")
    OUT.write_text(json.dumps(items, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    n_built = sum(e["role"] == "built" for e in items)
    print(f"{n_built} built, {len(items) - n_built} contributing, "
          f"{sum(merged.values())} merged PRs -> {OUT}")


if __name__ == "__main__":
    main()
