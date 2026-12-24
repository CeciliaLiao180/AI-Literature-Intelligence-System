import json
from dataclasses import asdict
from pathlib import Path
from literature_intelligence.collectors.pubmed import PubMedClient

root = Path(__file__).resolve().parents[2]
pmids = ["42056282", "42393307", "42749890", "42537461", "41937947", "41061702", "41802194"]
client = PubMedClient()
records = [asdict(record) for record in client.fetch(pmids)]
search = client.search("10.14336/AD.2026.1422[doi]", retmax=3)
extra = [asdict(record) for record in client.fetch(search.pmids)]
output = {"records": records, "neurodermatology_search": search.pmids, "neurodermatology_records": extra}
path = root / "data/previews/aging_supplement_records_by_id.json"
path.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"fetched": [r["pmid"] for r in records], "neurodermatology": search.pmids}, ensure_ascii=False))
