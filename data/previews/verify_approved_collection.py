import hashlib
import json
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parents[2]
site = root / "site"
data = json.loads((site / "data/site-data.json").read_text(encoding="utf-8"))
manifest = json.loads((site / "data/site-manifest.json").read_text(encoding="utf-8"))
expected = {
    "weight_management": {"41580165", "42356469", "42695398", "43205065", "42409346", "41742426", "41534526", "43085701", "42785535", "43110340"},
    "musculoskeletal_health": {"41354462", "41475979", "41211636", "42482368", "43108174", "41829888", "41581926", "42448704", "42386282", "43159981"},
}
papers = data["papers"]
pmids = [p["identifiers"].get("pmid") for p in papers if p["identifiers"].get("pmid")]
assert len(papers) == 44
duplicates = {pmid: count for pmid, count in Counter(pmids).items() if count > 1}
assert not duplicates, duplicates
assert not {"42830273", "42896625"}.intersection(pmids)
assert data["summary"]["retrieved"] == 47
assert data["summary"]["included"] == 44
assert data["summary"]["quality_pass"] == 44
for domain in data["domains"]:
    selected = [p for p in papers if domain["code"] in p["domain_codes"]]
    assert domain["paper_count"] == len(selected) == len(domain["paper_ids"])
    if domain["code"] in expected:
        actual = {p["identifiers"]["pmid"] for p in selected}
        assert actual == expected[domain["code"]], (domain["code"], actual ^ expected[domain["code"]])
        assert len(actual) == 10
        page = (site / f"domains/{domain['slug']}.html").read_text(encoding="utf-8")
        assert "本领域共 10 篇" in page
for paper in papers:
    assert (site / f"papers/{paper['paper_id']}.html").is_file()
valid_ids = {p["paper_id"] for p in papers}
for batch in data["batches"]:
    assert set(batch["paper_ids"]).issubset(valid_ids)
    assert batch["paper_count"] == len(batch["paper_ids"])
for archive in data["archives"]:
    assert set(archive["paper_ids"]).issubset(valid_ids)
    for domain in data["domains"]:
        count = archive["domain_counts"].get(domain["code"], 0)
        if count:
            path = site / "archive" / archive["slug"] / domain["slug"] / "index.html"
            page = path.read_text(encoding="utf-8")
            assert f"本期{domain['short_name']} {count} 篇" in page
for relative, expected_hash in manifest["files"].items():
    path = site / relative
    assert path.is_file(), relative
    assert hashlib.sha256(path.read_bytes()).hexdigest() == expected_hash, relative
assert manifest["counts"]["papers"] == 44
print(json.dumps({
    "total": len(papers),
    "domain_counts": {d["code"]: d["paper_count"] for d in data["domains"]},
    "archive_domain_pages": sum(1 for name in manifest["files"] if name.startswith("archive/") and name.count("/") == 3),
    "manifest_files_verified": len(manifest["files"]),
    "summary": data["summary"],
}, ensure_ascii=False, indent=2))
