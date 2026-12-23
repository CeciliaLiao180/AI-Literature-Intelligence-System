import json
import unittest
from datetime import date
from pathlib import Path

from literature_intelligence.pipeline.domain_entry_query_run import build_entry_specs


ROOT = Path(__file__).resolve().parents[1]


class DomainEntryQueryTests(unittest.TestCase):
    def test_builds_only_the_two_confirmed_aging_entries(self) -> None:
        entries = json.loads((ROOT / "config/domain_entry_queries.v1.json").read_text(encoding="utf-8"))
        update = json.loads((ROOT / "config/update.v1.json").read_text(encoding="utf-8"))
        specs = build_entry_specs(entries, update, date(2026, 12, 24))
        self.assertEqual([item.route for item in specs], ["entry_3_natural_nutrition", "entry_4_priority_journals"])
        self.assertTrue(all(item.domain_code == "healthy_aging" for item in specs))
        self.assertEqual(specs[0].mindate, "2025/12/24")
        self.assertEqual(specs[0].maxdate, "2026/12/23")
        self.assertIn('"Aging"[mh]', specs[0].query)
        self.assertIn('"Nat Aging"[jour]', specs[1].query)
        self.assertIn("hasabstract", specs[0].query)


if __name__ == "__main__":
    unittest.main()
