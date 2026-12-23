from __future__ import annotations

import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from literature_intelligence.pipeline.static_site import (
    _attach_collections,
    _build_archives,
    _electronic_publication_date,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class ElectronicDateTests(unittest.TestCase):
    def test_reads_electronic_article_date_with_actual_precision(self) -> None:
        for parts, expected_value, expected_precision in (
            (("2026", "12", "15"), "2026-12-15", "day"),
            (("2026", "12", None), "2026-12", "month"),
            (("2026", None, None), "2026", "year"),
        ):
            year, month, day = parts
            with self.subTest(parts=parts):
                result = _electronic_publication_date(
                    {
                        "article_dates": [
                            {
                                "date_type": "Electronic",
                                "year": year,
                                "month": month,
                                "day": day,
                            }
                        ]
                    }
                )
                self.assertEqual(result["value"], expected_value)
                self.assertEqual(result["precision"], expected_precision)

    def test_missing_electronic_date_does_not_fallback_to_other_dates(self) -> None:
        result = _electronic_publication_date(
            {
                "article_dates": [],
                "history_dates": [
                    {"pub_status": "entrez", "year": "2026", "month": "1", "day": "2"}
                ],
                "normalized_date": "2027-01-01",
            }
        )
        self.assertIsNone(result["value"])
        self.assertEqual(result["precision"], "unknown")

    def test_current_snapshot_has_verified_present_and_missing_cases(self) -> None:
        data = json.loads(
            (PROJECT_ROOT / "site" / "data" / "site-data.json").read_text(
                encoding="utf-8"
            )
        )
        results = [
            _electronic_publication_date(paper["publication_date_metadata"])
            for paper in data["papers"]
        ]
        self.assertEqual(sum(item["value"] is not None for item in results), 9)
        self.assertEqual(sum(item["value"] is None for item in results), 3)


class CollectionAndEditionTests(unittest.TestCase):
    def test_collection_membership_reuses_one_paper_record(self) -> None:
        config = json.loads(
            (PROJECT_ROOT / "config" / "collections.v1.json").read_text(
                encoding="utf-8"
            )
        )
        config["items"] = [
            {
                "paper_id": 1,
                "domain_code": "immune_health",
                "category": "foundational",
                "topic": "免疫稳态",
                "recommendation_reason": "长期参考",
            },
            {
                "paper_id": 1,
                "domain_code": "immune_health",
                "category": "recent_progress",
                "topic": "免疫稳态",
                "recommendation_reason": "机制创新",
            },
        ]
        data = {
            "papers": [{"paper_id": 1, "domain_codes": ["immune_health"]}],
            "domains": [{"code": "immune_health"}],
        }
        _attach_collections(data, config)
        self.assertEqual(len(data["papers"]), 1)
        self.assertEqual(len(data["papers"][0]["collection_memberships"]), 2)
        current_year = datetime.now(timezone.utc).year
        self.assertEqual(
            data["collections"]["time_labels"]["recent_progress"],
            "近3-5年",
        )

    def test_archive_issue_numbers_are_chronological_within_each_year(self) -> None:
        batches = [
            {
                "batch_id": "b2",
                "edition_date": "2026-11-12",
                "edition_type": "weekly",
                "title": "第二期",
                "status": "published",
                "paper_ids": [],
            },
            {
                "batch_id": "b1",
                "edition_date": "2026-09-07",
                "edition_type": "weekly",
                "title": "第一期",
                "status": "published",
                "paper_ids": [],
            },
        ]
        archives = _build_archives(batches, [], [])
        self.assertEqual(
            [item["edition_label"] for item in archives],
            ["2026年第2期", "2026年第1期"],
        )


if __name__ == "__main__":
    unittest.main()
