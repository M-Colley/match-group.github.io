"""Tests for scripts/update_repos.py with a simulated GitHub API (no network).

Run: python -m unittest discover scripts
"""
import importlib.util
import json
import random
import re
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

SCRIPT = Path(__file__).with_name("update_repos.py")


def load_script():
    spec = importlib.util.spec_from_file_location("update_repos", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class SearchResultCapTest(unittest.TestCase):
    """The search API returns at most 1000 results per query; counts must still be exact."""

    def test_counts_every_merged_pr_beyond_1000_results(self):
        rng = random.Random(7)
        truth = {"MyoHub/myosuite": 400, "eclipse-sumo/sumo": 300, "easystats/insight": 250,
                 "citylearn-project/CityLearn": 60}
        prs = [(date(2025, 1, 1) + timedelta(days=rng.randrange(700)), repo)
               for repo, n in truth.items() for _ in range(n)]
        prs += [(date(2019, 1, 1) + timedelta(days=rng.randrange(2500)), f"other{i % 97}/repo") for i in range(490)]
        rng.shuffle(prs)  # arbitrary result order, as with the API's "best match" sort
        canonical = {name.lower(): name for name in truth}

        def fake_get(path, params=None):
            if path.startswith("/users/"):
                return []
            if path == "/search/issues":
                window = re.search(r"merged:(\S+)\.\.(\S+)", params["q"])
                hits = [repo for day, repo in prs if not window or
                        date.fromisoformat(window.group(1)) <= day <= date.fromisoformat(window.group(2))]
                page = params["page"]
                items = hits[:1000][(page - 1) * 100:page * 100]  # the API's 1000-result cap
                return {"total_count": len(hits),
                        "items": [{"repository_url": f"https://api.github.com/repos/{r}"} for r in items]}
            full = canonical.get(path[len("/repos/"):].lower(), path[len("/repos/"):])
            owner, name = full.split("/")
            return {"full_name": full, "name": name, "owner": {"login": owner}, "html_url": f"https://github.com/{full}",
                    "description": "", "language": "", "stargazers_count": 0, "fork": False, "private": False,
                    "archived": False}

        tmp = Path(tempfile.mkdtemp())
        (tmp / "config.yml").write_text("user: M-Colley\nmin_merged_prs: 51\nbuilt: []\ncontributing: []\n", encoding="utf-8")
        script = load_script()
        script.get, script.time.sleep = fake_get, lambda seconds: None
        script.CONFIG, script.OUT = tmp / "config.yml", tmp / "repos.json"
        script.main()

        counted = {f"{e['owner']}/{e['name']}": e["merged_prs"]
                   for e in json.loads(script.OUT.read_text(encoding="utf-8")) if e["role"] == "contributing"}
        self.assertEqual(counted, truth)


if __name__ == "__main__":
    unittest.main()
