from __future__ import annotations

import json
import unittest
import urllib.error

from literature_intelligence.collectors.europe_pmc import (
    EuropePMCClient,
    EuropePMCResponseError,
)


class EuropePMCClientTests(unittest.TestCase):
    def test_health_check_uses_fields_without_literature_search(self) -> None:
        calls = []

        def transport(url: str, timeout: float) -> bytes:
            calls.append((url, timeout))
            return json.dumps(
                {"searchTermList": {"searchTerms": [{"term": "TITLE"}, {"term": "DOI"}]}}
            ).encode()

        result = EuropePMCClient(transport=transport, max_attempts=1).health_check()
        self.assertEqual(result.status, "connected")
        self.assertEqual(result.field_count, 2)
        self.assertFalse(result.retrieval_enabled)
        self.assertEqual(len(calls), 1)
        self.assertIn("/fields?format=json", calls[0][0])
        self.assertNotIn("/search", calls[0][0])

    def test_health_check_rejects_invalid_payload(self) -> None:
        client = EuropePMCClient(transport=lambda url, timeout: b"{}", max_attempts=1)
        with self.assertRaises(EuropePMCResponseError):
            client.health_check()

    def test_permanent_http_error_is_not_retried(self) -> None:
        calls = []

        def transport(url: str, timeout: float) -> bytes:
            calls.append(url)
            raise urllib.error.HTTPError(url, 404, "Not Found", {}, None)

        client = EuropePMCClient(transport=transport, max_attempts=3)
        with self.assertRaisesRegex(Exception, "HTTP error 404"):
            client.health_check()
        self.assertEqual(len(calls), 1)


if __name__ == "__main__":
    unittest.main()
