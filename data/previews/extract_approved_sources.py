import json
from pathlib import Path
import html
import re

root = Path(__file__).resolve().parents[2]
pmids = [
    "41580165", "42356469", "42695398", "43205065", "42409346", "41742426", "41534526",
    "41354462", "41475979", "41211636", "42482368", "43108174", "41829888", "41581926", "42448704",
]
source = json.loads((root / "data/candidate_runs/2026-12-24_revised_selection.json").read_text(encoding="utf-8"))
records = {row["pmid"]: row["record"] for row in source["items"]}
page = (root / "data/previews/review/2026-12-24-candidates/index.html").read_text(encoding="utf-8")
candidate_text = {}
for article in re.findall(r"<article\b[^>]*>(.*?)</article>", page, flags=re.DOTALL):
    match = re.search(r"pubmed\.ncbi\.nlm\.nih\.gov/(\d+)/", article)
    if match and match.group(1) in pmids:
        text = html.unescape(re.sub(r"<[^>]+>", " ", article))
        candidate_text[match.group(1)] = " ".join(text.split())
lines = []
for pmid in pmids:
    record = records[pmid]
    lines.extend([
        f"===== {pmid} =====",
        f"TITLE: {record['title']}",
        f"JOURNAL: {record['journal']}",
        f"TYPE: {', '.join(record['publication_types'])}",
        f"CHINESE: {candidate_text.get(pmid, '未找到')}",
        f"ABSTRACT: {record['abstract']}",
        "",
    ])
out = root / "data/previews/approved_sources.txt"
out.write_text("\n".join(lines), encoding="utf-8")
print(out)
