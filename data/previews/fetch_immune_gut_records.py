import json
import time
import urllib.parse
import urllib.request
from dataclasses import asdict
from pathlib import Path

from literature_intelligence.collectors.pubmed import PubMedClient

root = Path(__file__).resolve().parents[2]
selection = {
    "immune_modulation": [
        "Regulation of intestinal microbiota enhancement of immune mechanisms by traditional Chinese medicine polysaccharides",
        "Effects of probiotic fermentation on Gracilaria bailinae polysaccharides: Characterization and immunomodulatory potency",
        "Sarcandra glabra: phytochemistry, pharmacological activities, and its role in mucosal immunity and digestive diseases",
        "The LAV-BPIFB4-Platelet-CD47 Axis: A Novel Mechanism Associated With Immune Resilience in Longevity",
        "Discovery of immune-activating molecules targeting TLR7/8 receptors from natural products",
        "Astragalus membranaceus and Its Bioactive Compounds: A Promising Multi-target Strategy Against Viral Infections and Associated Inflammation",
        "Dendritic fibrous nano-silica - Rehmannia glutinosa polysaccharide complex carrier enhances immune responses to an orally delivered model antigen",
        "Structural characterization of a novel pectic polysaccharide from Abelmoschi Corolla and evaluation of its immunological activities",
        "A pectic polysaccharide from Codonopsis pilosula alleviates cyclophosphamide-induced immunosuppression and intestinal immune dysregulation",
        "Orchestrating immunity and beyond: polysaccharides as multi-target regulators of inflammatory networks via gut microbiota and structure-dependent pathways",
    ],
    "gut_health": [
        "Microbial products trigger chemosensory dialogues through intestinal G protein-coupled receptors",
        "HMGB1 functions as a critical mediator of host defense at the gut mucosal barrier",
        "Gut microbe-derived N-acyl serinol lipids shape host postprandial metabolic homeostasis",
        "Microbiome signatures linked to cancer and treatment adverse events in a real-world cohort",
        "Gut microbiome profiling at multiple sclerosis onset as a potential early prognostic marker of disease course: evidence from an observational cohort study",
        "The Effects of a Prebiotic Formula Promoting Akkermansia muciniphila (AKK) on Gut Health: A Single-Centre, Randomised Controlled Trial",
        "The effects of a postbiotic supplement on biomarkers of microbiome, gastrointestinal, cardiometabolic, and immunometabolic health",
        "Exploring the prebiotic potential of commercial cellobiose: a randomized, controlled trial",
        "Bedside analysis of volatile organic compounds in exhaled human breath as non-invasive diagnostic tool for colon diseases",
        "Volatomics-based biomarkers for non-invasive diagnosis and monitoring of inflammatory bowel disease",
    ],
}
client = PubMedClient()
output = []
for domain, titles in selection.items():
    for index, title in enumerate(titles):
        if domain == "immune_modulation" and index == 9:
            query = urllib.parse.urlencode({"query": f'TITLE:"{title}"', "format": "json", "resultType": "core", "pageSize": 3})
            with urllib.request.urlopen("https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + query, timeout=60) as response:
                payload = json.load(response)
            records = payload.get("resultList", {}).get("result", [])
            output.append({"domain": domain, "query_title": title, "source": "europe_pmc", "records": records})
            print(json.dumps({"title": title, "source": "europe_pmc", "count": len(records), "found": [r.get("title") for r in records]}, ensure_ascii=False), flush=True)
        else:
            result = client.search(f'"{title}"[Title]', retmax=3)
            records = client.fetch(result.pmids)
            output.append({"domain": domain, "query_title": title, "source": "pubmed", "records": [asdict(r) for r in records]})
            print(json.dumps({"title": title, "source": "pubmed", "count": result.count, "found": [r.title for r in records]}, ensure_ascii=False), flush=True)
        time.sleep(0.4)
path = root / "data/previews/immune_gut_records.json"
path.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(path)
