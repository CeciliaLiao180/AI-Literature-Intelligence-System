import json
from pathlib import Path
root = Path(__file__).resolve().parents[2]
data = json.loads((root / "data/previews/aging_supplement_records_by_id.json").read_text(encoding="utf-8"))
lines = []
for record in [*data["neurodermatology_records"], *data["records"]]:
    lines.extend([f"===== {record['pmid']} =====", f"TITLE: {record['title']}", f"JOURNAL: {record['journal']}", f"DOI: {record['doi']}", f"TYPES: {record['publication_types']}", f"ABSTRACT: {record['abstract']}", ""])
out = root / "data/previews/aging_abstracts.txt"
out.write_text("\n".join(lines), encoding="utf-8")
print(out)
