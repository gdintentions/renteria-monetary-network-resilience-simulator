"""Keep the public evidence and the portfolio listing together on every release."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "portfolio_projects" / "humanityloop"


class HumanityLoopRelease(unittest.TestCase):
    def test_published_aggregate_is_frozen(self):
        self.assertEqual(hashlib.sha256((PROJECT / "counts.csv").read_bytes()).hexdigest(),
                         "e091b4ef39c76d1c6529d3656b09c61172c9c5cd3dc406de39e5b19fd5e4deac")

    def test_public_audit(self):
        subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", str(PROJECT),
                        "-p", "test_audit.py"], cwd=PROJECT, check=True)

    def test_registered_and_discoverable(self):
        manifest = json.loads((ROOT / "docs/RELEASE_GATES.json").read_text(encoding="utf-8"))
        self.assertIn("humanityloop-research", {p["id"] for p in manifest["projects"]})
        link = "portfolio_projects/humanityloop/README.md"
        for path in ("START_HERE.md", "hosted_demo/portfolio.html", "docs/GOVERNED_RAG_CASE_STUDY.md"):
            self.assertIn(link, (ROOT / path).read_text(encoding="utf-8"))
        self.assertIn("../humanityloop/README.md",
                      (PROJECT.parent / "jev-routed-genai-support-desk/README.md").read_text(encoding="utf-8"))
        self.assertTrue((PROJECT / "table-iv.png").is_file())
