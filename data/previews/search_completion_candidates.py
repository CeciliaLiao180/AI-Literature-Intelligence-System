import json
from dataclasses import asdict
from pathlib import Path
from literature_intelligence.collectors.pubmed import PubMedClient

root = Path(__file__).resolve().parents[2]
config = json.loads((root / "config/domain_entry_queries.v1.json").read_text(encoding="utf-8"))
routes = {"entry_2_intake_gut_metabolism", "entry_4_bone_remodeling"}
client = PubMedClient()
output = {}
for spec in config["entries"]:
    if spec["route"] not in routes:
        continue
    result = client.search(spec["query"], retmax=spec["limit"], mindate="2025/12/24", maxdate="2026/12/24")
    records = client.fetch(result.pmids)
    output[spec["route"]] = {"query": spec["query"], "count": result.count, "mindate": "2025/12/24", "maxdate": "2026/12/24", "records": [asdict(record) for record in records]}
    print(f"\n## {spec['route']}: {result.count} hits")
    for record in records:
        print(f"{record.pmid}\t{record.title}\t{' | '.join(record.publication_types)}")
(root / "data/previews/completion_candidate_search.json").write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
