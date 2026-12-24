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


if __name__ == "__main__":
    unittest.main()
