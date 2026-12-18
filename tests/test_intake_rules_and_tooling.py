"""Unit tests for meta.schema.json, sync_bank README sync, validate.py checks, and note leak rules."""

from __future__ import annotations

import hashlib
import json
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "python"))
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "tests"))

import sync_bank  # noqa: E402
import validate  # noqa: E402
from test_quality_regressions import CONTENT_LEAK_RE, NOTE_LEAK_RE  # noqa: E402


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


class TestIntakeRulesAndTooling(unittest.TestCase):
    def test_meta_schema_matches_all_courses(self) -> None:
        schema = json.loads((ROOT / "schema" / "meta.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(schema["properties"]["schema_version"]["const"], "1.0")
        allowed_categories = set(schema["properties"]["category"]["enum"])
        self.assertEqual(allowed_categories, {"common", "professional"})
        required_keys = set(schema["required"])

        manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
        for entry in manifest["courses"]:
            meta = json.loads((ROOT / entry["paths"]["meta"]).read_text(encoding="utf-8"))
            self.assertTrue(required_keys.issubset(meta.keys()), entry["code"])
            self.assertIn(meta["category"], allowed_categories, entry["code"])

    def test_note_leak_regex_allows_ocr_and_original_in_notes_only(self) -> None:
        audit_note = "扫描图直读，待复查；已核对原件与 OCR"
        self.assertIsNone(NOTE_LEAK_RE.search(audit_note))
        self.assertIsNotNone(CONTENT_LEAK_RE.search(audit_note))
        self.assertIsNotNone(NOTE_LEAK_RE.search("由子代理转写"))
        self.assertIsNotNone(NOTE_LEAK_RE.search("work/tmp/file.json"))

    def test_update_readme_table_syncs_existing_figures_and_years(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            for code, fig_count in (("C1", 2), ("C2", 0), ("C3", 5), ("C4", 0)):
                assets = root / "courses" / code / "assets"
                assets.mkdir(parents=True)
                for i in range(fig_count):
                    (assets / f"fig{i}.svg").write_text("<svg/>", encoding="utf-8")

            readme = root / "README.md"
            readme.write_text(
                "\n".join([
                    "| 课号 | 课程 | 总题数 | `official` | `community` | `ai` | 隔离 | 真题年份 | 知识点 |",
                    "| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |",
                    "| `C1` | 课程一 | 10 | 5 | 0 | 5 | 0 | 2020–2023 | 12 |",
                    "| `C2` | 课程二（含 3 张解图） | 8 | 8 | 0 | 0 | 0 | 2018、2024、2025 | 6 |",
                    "| `C3` | 课程三（含 3 张解图） | 6 | 0 | 0 | 6 | 0 | — | 4 |",
                    "| `C4` | 课程四 | 4 | 0 | 0 | 4 | 0 | 2022–2024 | 3 |",
                    "| **合计** | **4 门课程** | **28** | **13** | **0** | **15** | **0** | — | **25** |",
                    "",
                ]),
                encoding="utf-8",
                newline="\n",
            )
            entries = [
                {"code": "C1", "name": "课程一", "total": 10, "quarantined": 0, "by_origin": {"official": 5, "community": 0, "ai": 5}, "exam_years": [2020, 2025]},
                {"code": "C2", "name": "课程二", "total": 8, "quarantined": 0, "by_origin": {"official": 8, "community": 0, "ai": 0}, "exam_years": [2018, 2024, 2025]},
                {"code": "C3", "name": "课程三", "total": 6, "quarantined": 0, "by_origin": {"official": 0, "community": 0, "ai": 6}, "exam_years": [2024]},
                {"code": "C4", "name": "课程四", "total": 4, "quarantined": 0, "by_origin": {"official": 0, "community": 0, "ai": 4}, "exam_years": []},
            ]
            kp_by_code = {"C1": 12, "C2": 6, "C3": 4, "C4": 3}

            changed = sync_bank.update_readme_table(readme, entries, kp_by_code, check_only=False)
            self.assertTrue(changed)
            lines = readme.read_text(encoding="utf-8").splitlines()
            self.assertEqual(lines[2], "| `C1` | 课程一（含 2 张配图） | 10 | 5 | 0 | 5 | 0 | 2020–2025 | 12 |")
            self.assertEqual(lines[3], "| `C2` | 课程二 | 8 | 8 | 0 | 0 | 0 | 2018、2024、2025 | 6 |")
            self.assertEqual(lines[4], "| `C3` | 课程三（含 5 张解图） | 6 | 0 | 0 | 6 | 0 | 2024 | 4 |")
            self.assertEqual(lines[5], "| `C4` | 课程四 | 4 | 0 | 0 | 4 | 0 | 2022–2024 | 3 |")
            self.assertFalse(sync_bank.update_readme_table(readme, entries, kp_by_code, check_only=True))

    def test_validate_catches_meta_batch_and_origin_detail_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            cdir = root / "courses" / "TST101"
            cdir.mkdir(parents=True)

            q = {
                "id": "TST101-q1",
                "course_code": "TST101",
                "schema_version": "1.0",
                "type": "solve",
                "stem": {"md": "Find $x$.", "figures": []},
                "options": [],
                "answer": {"md": "$1$", "figures": [], "origin": "ai", "origin_detail": ""},
                "solution": {"md": "Step 1.", "steps": ["Step 1."], "figures": []},
                "tags": {"kp_ids": ["kp.1"], "keywords": ["k"], "difficulty": 2},
                "source": {
                    "kind": "exam_paper",
                    "batch": "unregistered_batch",
                    "ref": "2026 final",
                    "year": 2026,
                    "term": "2025-2026-2",
                    "exam_kind": "final",
                    "url": None,
                    "rights": "third_party_exam",
                },
                "quality": {
                    "quarantined": False,
                    "quarantine_reason": None,
                    "confidence": None,
                    "note": None,
                    "overlap_hint": None,
                },
            }
            q_bytes = (json.dumps(q, ensure_ascii=False) + "\n").encode("utf-8")
            (cdir / "questions.jsonl").write_bytes(q_bytes)

            tax_bytes = json.dumps(
                {
                    "schema_version": "1.0",
                    "course_code": "TST101",
                    "nodes": [{"id": "kp.1", "parent_id": None, "level": 1, "name": "Topic", "chapter_ref": None}],
                },
                ensure_ascii=False,
            ).encode("utf-8")
            (cdir / "taxonomy.json").write_bytes(tax_bytes)

            meta = {
                "schema_version": "1.0",
                "code": "TST101",
                "name": "测试课",
                "name_en": "",
                "department": "数学科学学院",
                "category": "invalid_cat",
                "description": "desc",
                "stats": {
                    "total": 1,
                    "quarantined": 0,
                    "taxonomy_nodes": 1,
                    "by_origin": {"official": 0, "community": 0, "ai": 1},
                    "by_type": {"solve": 1},
                    "by_difficulty": {"1": 0, "2": 1, "3": 0, "4": 0, "5": 0},
                    "exam_years": [2026],
                },
                "batches": [],
                "known_notes": [],
                "files": {"questions": "courses/TST101/questions.jsonl", "taxonomy": "courses/TST101/taxonomy.json"},
                "sha256": {"questions": _sha256_bytes(q_bytes), "taxonomy": _sha256_bytes(tax_bytes)},
            }
            meta_bytes = json.dumps(meta, ensure_ascii=False).encode("utf-8")
            (cdir / "meta.json").write_bytes(meta_bytes)

            manifest = {
                "name": "USTC-Question-Bank",
                "schema_version": "1.0",
                "data_version": "0.1.0",
                "updated_at": "2026-12-18",
                "repository": "https://example.com/repo",
                "asset_base_url": None,
                "license": {"code_and_schema": "MIT", "question_content": "Third-party"},
                "stats": {"courses": 1, "questions": 1, "quarantined": 0, "by_origin": {"official": 0, "community": 0, "ai": 1}},
                "courses": [
                    {
                        "code": "TST101",
                        "name": "测试课",
                        "name_en": "",
                        "department": "数学科学学院",
                        "category": "invalid_cat",
                        "total": 1,
                        "quarantined": 0,
                        "by_origin": {"official": 0, "community": 0, "ai": 1},
                        "exam_years": [2026],
                        "paths": {
                            "meta": "courses/TST101/meta.json",
                            "taxonomy": "courses/TST101/taxonomy.json",
                            "questions": "courses/TST101/questions.jsonl",
                        },
                        "sha256": {
                            "meta": _sha256_bytes(meta_bytes),
                            "taxonomy": _sha256_bytes(tax_bytes),
                            "questions": _sha256_bytes(q_bytes),
                        },
                    }
                ],
            }
            (root / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False), encoding="utf-8", newline="\n")
            (root / "NOTICE.md").write_text("# Notice\n", encoding="utf-8", newline="\n")

            errors, warnings, _ = validate.validate_repo(root)
            joined_errors = "\n".join(errors)
            self.assertIn("missing or empty name_en", joined_errors)
            self.assertIn("invalid category", joined_errors)
            self.assertIn("empty answer.origin_detail", joined_errors)
            self.assertIn("unregistered source.batch 'unregistered_batch'", joined_errors)
            self.assertTrue(any("not attributed in NOTICE.md" in w for w in warnings))


if __name__ == "__main__":
    unittest.main()
