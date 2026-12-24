import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

root = Path(__file__).resolve().parents[2]
source_path = root / "data/previews/immune_gut_records.json"
selection = json.loads(source_path.read_text(encoding="utf-8"))
output = []
for row in selection:
    title = row["query_title"]
    query = urllib.parse.urlencode({"query": f'TITLE:"{title}"', "format": "json", "resultType": "core", "pageSize": 3})
    with urllib.request.urlopen("https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + query, timeout=60) as response:
        payload = json.load(response)
    records = payload.get("resultList", {}).get("result", [])
    output.append({**row, "records": records})
    print(json.dumps({"title": title, "count": len(records), "found": [{"title": r.get("title"), "pmid": r.get("pmid"), "id": r.get("id"), "source": r.get("source")} for r in records]}, ensure_ascii=False), flush=True)
    time.sleep(0.35)
path = root / "data/previews/immune_gut_records_complete.json"
path.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(path)
