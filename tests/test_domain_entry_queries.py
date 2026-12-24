import json
import unittest
from datetime import date
from pathlib import Path

from literature_intelligence.pipeline.domain_entry_query_run import build_entry_specs


ROOT = Path(__file__).resolve().parents[1]


class DomainEntryQueryTests(unittest.TestCase):
    def test_builds_confirmed_entries_for_three_domains(self) -> None:
        entries = json.loads((ROOT / "config/domain_entry_queries.v1.json").read_text(encoding="utf-8"))
        update = json.loads((ROOT / "config/update.v1.json").read_text(encoding="utf-8"))
        specs = build_entry_specs(entries, update, date(2026, 12, 24))
        self.assertEqual(len(specs), 10)
        self.assertEqual(
            {item.domain_code for item in specs},
            {"healthy_aging", "weight_management", "musculoskeletal_health"},
        )
        self.assertEqual(sum(item.domain_code == "weight_management" for item in specs), 4)
        self.assertEqual(sum(item.domain_code == "musculoskeletal_health" for item in specs), 4)
        self.assertEqual(specs[0].mindate, "2025/12/24")
        self.assertEqual(specs[0].maxdate, "2026/12/23")
        self.assertIn('"Aging"[mh]', specs[0].query)
        self.assertIn('"Nat Aging"[jour]', specs[1].query)
        self.assertIn('"Gastrointestinal Microbiome"[MeSH]', specs[-4].query)
        self.assertTrue(all("hasabstract" in item.query for item in specs))
        self.assertEqual(entries["selection_policy"]["domain_final_max"], 10)


if __name__ == "__main__":
    unittest.main()
