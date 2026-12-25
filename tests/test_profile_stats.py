import os
from datetime import date
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import update_profile_stats as stats


class CollectTests(unittest.TestCase):
    def test_collect_filters_repos_and_renders_stats(self):
        repos = [
            {"name": "alpha", "fork": False, "private": False, "stargazers_count": 2, "language": "Python"},
            {"name": "beta", "fork": False, "private": False, "stargazers_count": 1, "language": "C++"},
            {"name": "forked", "fork": True, "private": False, "stargazers_count": 99, "language": None},
            {"name": "tester", "fork": False, "private": False, "stargazers_count": 99, "language": None},
        ]
        calls = []

        def fake_get(path, params=None):
            calls.append((path, params))
            if path == "/users/tester/repos":
                return repos if params["page"] == 1 else []
            if path == "/repos/tester/alpha/languages":
                return {"Python": 75, "HTML": 25}
            if path == "/repos/tester/beta/languages":
                return {"C++": 25}
            if path == "/search/commits":
                return {"incomplete_results": False, "total_count": 7}
            raise AssertionError(path)

        with patch.object(stats, "get", side_effect=fake_get):
            data = stats.collect("tester", date(2026, 12, 25))

        self.assertEqual(data["projects"], 2)
        self.assertEqual(data["stars"], 3)
        self.assertEqual(data["commits"], 7)
        self.assertEqual(data["languages"], {"alpha": {"Python": 75, "HTML": 25}, "beta": {"C++": 25}})
        search = next(params for path, params in calls if path == "/search/commits")
        self.assertEqual(search["q"], "author:tester is:public author-date:2025-12-25..2026-12-25")

        with TemporaryDirectory() as tmp:
            stats.write_stats(data, tmp)
            overview = (Path(tmp) / "overview-light.svg").read_text(encoding="utf-8")
            languages = (Path(tmp) / "languages-light.svg").read_text(encoding="utf-8")
            self.assertIn("Снимок на 25.12.2026", overview)
            self.assertIn(">7<", overview)
            self.assertIn(">Python<", languages)
            self.assertIn("75,0%", languages)
            self.assertNotIn(">HTML<", languages)


class RequestTests(unittest.TestCase):
    def test_get_sends_token(self):
        with patch.dict(os.environ, {"GH_TOKEN": "test-token"}, clear=True), \
                patch.object(stats.subprocess, "run") as run:
            run.return_value = subprocess.CompletedProcess([], 0, "{}", "")
            self.assertEqual(stats.get("/repos/example/languages"), {})
            command = run.call_args.args[0]
            self.assertIn("Authorization: Bearer test-token", command)

    def test_get_reports_request_failure(self):
        with patch.dict(os.environ, {}, clear=True), patch.object(stats.subprocess, "run") as run:
            run.return_value = subprocess.CompletedProcess([], 22, "", "curl: (22) The requested URL returned error: 403")
            with self.assertRaisesRegex(RuntimeError, r"GitHub API request failed \(/repos/example/languages\)"):
                stats.get("/repos/example/languages")


if __name__ == "__main__":
    unittest.main()
