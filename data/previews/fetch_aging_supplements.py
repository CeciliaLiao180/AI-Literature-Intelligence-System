import json
import time
from dataclasses import asdict
from pathlib import Path

from literature_intelligence.collectors.pubmed import PubMedClient

root = Path(__file__).resolve().parents[2]
titles = [
    "Multimodal data analysis reveals asynchronous aging dynamics across female reproductive organs",
    "Cardiovascular Neurodermatology: The Skin-Vascular-Brain Axis in Menopause-Associated Estrogen Deficiency and Biological Aging",
    "Modulating IL-11-dependent matrix stiffness to delay ovarian aging",
    "Sex-specific biological aging clocks across organs and omics",
    "Galangin attenuates UVB-induced skin photoaging through SIRT1-dependent LC3 deacetylation and autophagy modulation",
    "Gynostemma pentaphyllum-derived extracellular vesicles alleviate skin aging by destabilizing STING",
    "Single-cell and spatial detection of senescent cells using DeepScence",
    "Integrated single-nucleus transcriptomic and chromatin accessibility analysis reveals key molecular basis of human testicular aging",
]
client = PubMedClient()
output = []
for title in titles:
    result = client.search(f'"{title}"[Title]', retmax=3)
    records = client.fetch(result.pmids)
    output.append({"query_title": title, "count": result.count, "records": [asdict(record) for record in records]})
    print(json.dumps({"query_title": title, "pmids": result.pmids, "titles": [r.title for r in records]}, ensure_ascii=False))
    time.sleep(0.4)
path = root / "data/previews/aging_supplement_records.json"
path.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(path)
