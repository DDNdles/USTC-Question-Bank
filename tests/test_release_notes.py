"""Release notes must stay under GitHub's 125000-character body limit."""

from __future__ import annotations

import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import render_release_notes  # noqa: E402


class TestReleaseNotes(unittest.TestCase):
    def test_cap_notes_never_exceeds_safe_limit(self) -> None:
        huge = "课程变更\n" * 40000
        capped = render_release_notes.cap_notes(huge)
        self.assertLessEqual(len(capped), render_release_notes.SAFE_NOTES_LIMIT)
        self.assertLessEqual(len(capped), render_release_notes.GITHUB_RELEASE_BODY_LIMIT)
        self.assertIn("截断", capped)

    def test_custom_notes_over_github_limit_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            render_release_notes.render_release_notes(
                tag="v0.30.2",
                custom="x" * (render_release_notes.GITHUB_RELEASE_BODY_LIMIT + 1),
            )

    def test_auto_notes_for_v0301_to_head_stay_under_limit(self) -> None:
        import subprocess

        missing = [
            tag
            for tag in ("v0.30.1", "v0.30.2")
            if subprocess.run(
                ["git", "rev-parse", "--verify", f"{tag}^{{commit}}"],
                cwd=ROOT,
                capture_output=True,
                text=True,
            ).returncode
            != 0
        ]
        if missing:
            self.skipTest(f"release tags not available: {', '.join(missing)}")

        manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
        notes = render_release_notes.build_auto_notes(
            tag="v0.30.2",
            prev="v0.30.1",
            manifest=manifest,
            sums="abc  ustc-question-bank.sqlite\n",
            root=ROOT,
        )
        self.assertLessEqual(len(notes), render_release_notes.SAFE_NOTES_LIMIT)
        self.assertIn("280", notes)
        self.assertIn("40,244", notes)
        self.assertNotIn("courses/001046/meta.json", notes)
        self.assertNotIn("```text\n courses/", notes)


if __name__ == "__main__":
    unittest.main()
