import json
from dataclasses import asdict
from pathlib import Path

from literature_intelligence.collectors.pubmed import PubMedClient

root = Path(__file__).resolve().parents[2]
config = json.loads((root / "config/domain_entry_queries.v1.json").read_text(encoding="utf-8"))
current = json.loads((root / "data/candidate_runs/2026-12-24_revised_selection.json").read_text(encoding="utf-8"))
routes = {
    "weight_management": {"entry_3_adipose_energy_targets", "entry_4_regional_adipose"},
    "musculoskeletal_health": {"entry_1_gut_joint_association", "entry_2_microbiome_mechanism"},
}
client = PubMedClient()
output = {}
for spec in config["entries"]:
    if spec["route"] not in routes.get(spec["domain_code"], set()):
        continue
    result = client.search(spec["query"], retmax=spec["limit"], mindate="2025/12/24", maxdate="2026/12/24")
    records = client.fetch(result.pmids)
    output[spec["route"]] = {
        "domain_code": spec["domain_code"],
        "query": spec["query"],
        "count": result.count,
        "mindate": "2025/12/24",
        "maxdate": "2026/12/24",
        "records": [asdict(record) for record in records],
    }
    print(f"\n## {spec['route']}: {result.count} hits, fetched {len(records)}")
    for record in records:
        print(f"{record.pmid}\t{record.publication_year}\t{record.title}\t{' | '.join(record.publication_types)}")
(root / "data/previews/revised_candidate_search.json").write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
