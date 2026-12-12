#!/usr/bin/env python3
"""Regenerate _data/repos.json for the repository carousel on the home page.

"Built by us": public, non-fork repositories owned by `user`, plus the `built` list in
scripts/repos_config.yml (co-developed repositories owned by others).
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

    # Public repositories owned by `user`. Forks are skipped: their upstreams count via merged PRs.
    owned, page = [], 1
    while batch := get(f"/users/{user}/repos", {"type": "owner", "per_page": 100, "page": page}):
        owned += batch
        page += 1
    owned = [r for r in owned if not r["fork"] and not r["private"]
             and (cfg.get("include_archived") or not r["archived"])]

    # Merged pull requests by `user` in repositories owned by others.
    merged: Counter = Counter()
    query = f"author:{user} type:pr is:merged -user:{user}"
    res: dict = {}
    for page in range(1, 11):  # the search API returns at most 1000 results
        res = get("/search/issues", {"q": query, "per_page": 100, "page": page}) or {}
        items = res.get("items", [])
        merged.update(i["repository_url"].split("/repos/", 1)[1].lower() for i in items)
        if len(items) < 100:
            break
        time.sleep(2.5)  # search API limit: 30 requests per minute
    if res.get("total_count", 0) > 1000:
        print(f"warning: {res['total_count']} merged PRs; counts cover the first 1000", file=sys.stderr)

    repos: dict[str, dict] = {}
    for r in owned:
        if r["full_name"].lower() not in exclude:
            repos[r["full_name"].lower()] = entry(r, "built", merged.get(r["full_name"].lower(), 0), descriptions)

    wanted = {name.lower(): "built" for name in cfg.get("built") or []}
    for name in cfg.get("contributing") or []:
        wanted.setdefault(name.lower(), "contributing")
    for name, count in merged.items():
        if count >= min_merged:
            wanted.setdefault(name, "contributing")
    for name, role in wanted.items():
        if name in repos or name in exclude:
            continue
        repo = get(f"/repos/{name}")
        if not repo or repo.get("private"):
            print(f"skipped {name}: not found or private", file=sys.stderr)
            continue
        repos[name] = entry(repo, role, merged.get(name, 0), descriptions)

    # Alternate built (most starred first) and contributed (most merged PRs first) repositories.
    built = sorted((e for e in repos.values() if e["role"] == "built"), key=lambda e: (-e["stars"], e["name"].lower()))
    contrib = sorted((e for e in repos.values() if e["role"] != "built"),
                     key=lambda e: (-e["merged_prs"], -e["stars"], e["name"].lower()))
    items = [e for pair in zip_longest(built, contrib) for e in pair if e]
    for e in items:
        e.pop("stars")
    OUT.write_text(json.dumps(items, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    n_built = sum(e["role"] == "built" for e in items)
    print(f"{n_built} built, {len(items) - n_built} contributing, "
          f"{sum(merged.values())} merged PRs -> {OUT}")


if __name__ == "__main__":
    main()
