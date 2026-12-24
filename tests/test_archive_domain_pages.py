import json
import tempfile
import unittest
from pathlib import Path

from literature_intelligence.pipeline.static_site import generate_site


class ArchiveDomainPageTests(unittest.TestCase):
    def test_domain_tags_link_to_filtered_edition_pages(self) -> None:
        root = Path(__file__).resolve().parents[1]
        data = json.loads((root / "site/data/site-data.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "site"
            generate_site(data, output)
            for archive in data["archives"]:
                edition = (output / "archive" / archive["slug"] / "index.html").read_text(encoding="utf-8")
                for domain in data["domains"]:
                    count = archive.get("domain_counts", {}).get(domain["code"], 0)
                    if not count:
                        continue
                    relative = f'archive/{archive["slug"]}/{domain["slug"]}/index.html'
                    self.assertIn(relative, {*json.loads((output / "data/site-manifest.json").read_text(encoding="utf-8"))["files"]})
                    self.assertIn(f'href="{domain["slug"]}/"', edition)
                    page = (output / relative).read_text(encoding="utf-8")
                    self.assertEqual(page.count('<li class="paper-row">'), count)
                    self.assertIn("返回本期全部文献", page)
                    self.assertIn(f'href="../{domain["slug"]}/"', page)
                    self.assertTrue((output / "archive" / archive["slug"] / domain["slug"] / ".." / f'{domain["slug"]}/index.html').resolve().is_file())

    def test_regeneration_cleans_previous_manifest_without_deleting_reviews(self) -> None:
        root = Path(__file__).resolve().parents[1]
        data = json.loads((root / "site/data/site-data.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "site"
            generate_site(data, output)
            manifest_path = output / "data/site-manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["files"]["papers/stale.html"] = "stale"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            stale = output / "papers/stale.html"
            stale.write_text("stale", encoding="utf-8")
            review = Path(temp_dir) / "review-source/selection.html"
            review.parent.mkdir(parents=True)
            review.write_text("keep review", encoding="utf-8")

            generate_site(data, output)

            self.assertFalse(stale.exists())
            self.assertEqual(review.read_text(encoding="utf-8"), "keep review")


if __name__ == "__main__":
    unittest.main()
