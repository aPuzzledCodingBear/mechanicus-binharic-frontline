import subprocess
import sys
from pathlib import Path
import unittest


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


class DemoTests(unittest.TestCase):
    def test_runnable_demo_executes_default_showcase(self):
        completed = subprocess.run(
            [sys.executable, str(REPOSITORY_ROOT / "demo" / "run_demo.py")],
            cwd=REPOSITORY_ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertIn("Decision          ACCEPT", completed.stdout)
        self.assertIn("BSP integrity     VALID", completed.stdout)
        self.assertIn("Transition        DIVERGENT_SUCCESSOR", completed.stdout)

    def test_static_demo_is_self_contained(self):
        page = (REPOSITORY_ROOT / "demo" / "index.html").read_text(encoding="utf-8")
        self.assertIn("<!doctype html>", page.casefold())
        self.assertIn("0.836", page)
        self.assertNotIn("<script", page.casefold())
        self.assertNotIn("http://", page)
        self.assertNotIn("https://", page)


if __name__ == "__main__":
    unittest.main()
