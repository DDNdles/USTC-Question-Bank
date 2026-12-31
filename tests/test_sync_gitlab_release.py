"""Tests for scripts/sync_gitlab_release.py upload resilience and link syncing."""

from __future__ import annotations

import pathlib
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import sync_gitlab_release  # noqa: E402


class TestSyncGitLabRelease(unittest.TestCase):
    def test_curl_upload_disables_expect_sets_timeouts_and_retries(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            fp = pathlib.Path(td) / "asset.sqlite"
            fp.write_bytes(b"sqlite")

            calls: list[tuple[list[str], str]] = []
            responses = [
                subprocess.CompletedProcess(
                    args=[],
                    returncode=28,
                    stdout="\nHTTP_CODE:100\n",
                    stderr="Operation too slow",
                ),
                subprocess.CompletedProcess(
                    args=[],
                    returncode=0,
                    stdout='{"message":"201 Created"}\nHTTP_CODE:201\n',
                    stderr="",
                ),
            ]

            def fake_run(cmd: list[str], input: str, text: bool, capture_output: bool):
                calls.append((cmd, input))
                return responses[len(calls) - 1]

            with mock.patch.object(sync_gitlab_release.subprocess, "run", side_effect=fake_run):
                code, body = sync_gitlab_release.curl_upload(
                    "https://git.ustc.edu.cn/api/v4/example",
                    "secret-token",
                    "PUT",
                    fp,
                    max_attempts=2,
                    retry_delay=0,
                )

            self.assertEqual(code, 201)
            self.assertIn("201 Created", body)
            self.assertEqual(len(calls), 2)
            cmd, cfg = calls[0]
            self.assertIn("--speed-limit", cmd)
            self.assertIn("--speed-time", cmd)
            self.assertIn("--max-time", cmd)
            self.assertNotIn("secret-token", " ".join(cmd))
            self.assertIn('header = "Expect:"', cfg)
            self.assertIn('header = "PRIVATE-TOKEN: secret-token"', cfg)

    def test_curl_upload_does_not_retry_non_retryable_http_status(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            fp = pathlib.Path(td) / "asset.sqlite"
            fp.write_bytes(b"sqlite")

            with mock.patch.object(
                sync_gitlab_release.subprocess,
                "run",
                return_value=subprocess.CompletedProcess(
                    args=[],
                    returncode=0,
                    stdout="payload too large\nHTTP_CODE:413\n",
                    stderr="",
                ),
            ) as m_run:
                code, _ = sync_gitlab_release.curl_upload(
                    "https://git.ustc.edu.cn/api/v4/example",
                    "secret-token",
                    "PUT",
                    fp,
                    max_attempts=3,
                    retry_delay=0,
                )

            self.assertEqual(code, 413)
            self.assertEqual(m_run.call_count, 1)

    def test_sync_existing_release_links_replaces_stale_mirror_link(self) -> None:
        existing_links = [
            {
                "id": 11,
                "name": "ustc-question-bank.sqlite (GitHub mirror)",
                "url": "https://github.com/DDNdles/USTC-Question-Bank/releases/download/v0.30.2/ustc-question-bank.sqlite",
            },
            {
                "id": 12,
                "name": "SHA256SUMS.txt",
                "url": "https://git.ustc.edu.cn/pkg/SHA256SUMS.txt",
            },
        ]
        new_links = [
            {
                "name": "ustc-question-bank.sqlite",
                "url": "https://git.ustc.edu.cn/pkg/ustc-question-bank.sqlite",
                "link_type": "package",
            },
            {
                "name": "SHA256SUMS.txt",
                "url": "https://git.ustc.edu.cn/pkg/SHA256SUMS.txt",
                "link_type": "package",
            },
        ]

        api_calls: list[tuple[str, str, dict | None]] = []

        def fake_api(base_url, token, method, path, payload=None):
            api_calls.append((method, path, payload))
            return 201 if method == "POST" else 200, {}

        with mock.patch.object(sync_gitlab_release, "api_request", side_effect=fake_api):
            sync_gitlab_release.sync_existing_release_links(
                "https://git.ustc.edu.cn",
                "tok",
                "/projects/p/releases/v0.30.2",
                existing_links,
                new_links,
            )

        self.assertEqual(
            api_calls,
            [
                (
                    "POST",
                    "/projects/p/releases/v0.30.2/assets/links",
                    new_links[0],
                ),
                (
                    "DELETE",
                    "/projects/p/releases/v0.30.2/assets/links/11",
                    None,
                ),
            ],
        )

    def test_sync_existing_release_links_skips_mirror_when_direct_exists(self) -> None:
        existing_links = [
            {
                "id": 21,
                "name": "ustc-question-bank.sqlite",
                "url": "https://git.ustc.edu.cn/pkg/ustc-question-bank.sqlite",
            }
        ]
        new_links = [
            {
                "name": "ustc-question-bank.sqlite (GitHub mirror)",
                "url": "https://github.com/DDNdles/USTC-Question-Bank/releases/download/v0.30.2/ustc-question-bank.sqlite",
                "link_type": "other",
            }
        ]

        with mock.patch.object(sync_gitlab_release, "api_request") as m_api:
            sync_gitlab_release.sync_existing_release_links(
                "https://git.ustc.edu.cn",
                "tok",
                "/projects/p/releases/v0.30.2",
                existing_links,
                new_links,
            )

        m_api.assert_not_called()


if __name__ == "__main__":
    unittest.main()
