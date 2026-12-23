from __future__ import annotations

import argparse
import json
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from literature_intelligence.collectors.pubmed import PubMedClient
from literature_intelligence.config import Settings
from literature_intelligence.pipeline.pubmed_candidate_dry_run import QuerySpec, run_candidate_dry_run


def build_entry_specs(config: dict, update: dict, run_date: date) -> list[QuerySpec]:
    retrieval = update["retrieval"]
    start = run_date - timedelta(days=retrieval["lookback_days"])
    end = run_date - timedelta(days=1)
    return [
        QuerySpec(
            domain_code=item["domain_code"],
            domain_name=item["domain_name"],
            route=item["route"],
            query=f'({item["query"]}) AND {retrieval["base_filter"]}',
            limit=item["limit"],
            mindate=start.strftime("%Y/%m/%d"),
            maxdate=end.strftime("%Y/%m/%d"),
            datetype=retrieval["pubmed_date_field"],
            sort=retrieval["sort"],
        )
        for item in config["entries"]
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description="Run explicitly configured domain-entry PubMed queries.")
    parser.add_argument("--entries", type=Path, default=Path("config/domain_entry_queries.v1.json"))
    parser.add_argument("--update", type=Path, default=Path("config/update.v1.json"))
    parser.add_argument("--run-date", type=date.fromisoformat)
    parser.add_argument("--existing-site-data", type=Path, default=Path("site/data/site-data.json"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    config = json.loads(args.entries.read_text(encoding="utf-8"))
    update = json.loads(args.update.read_text(encoding="utf-8"))
    run_date = args.run_date or datetime.now(timezone.utc).date()
    existing = json.loads(args.existing_site_data.read_text(encoding="utf-8"))
    history = {paper["identifiers"]["pmid"] for paper in existing["papers"] if paper["identifiers"].get("pmid")}
    settings = Settings.from_env()
    client = PubMedClient(
        api_key=settings.ncbi_api_key,
        email=settings.ncbi_email,
        tool=settings.ncbi_tool,
        timeout_seconds=25,
        max_attempts=3,
    )
    specs = build_entry_specs(config, update, run_date)
    report = run_candidate_dry_run(
        source=client,
        specs=specs,
        per_domain_hard_cap=update["retrieval"]["per_domain_hard_cap"],
        historical_pmids=history,
    )
    report["entry_configuration"] = {
        "path": args.entries.as_posix(),
        "entries": [{"route": item["route"], "name": item["name"]} for item in config["entries"]],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"output": args.output.as_posix(), **report["summary"]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
