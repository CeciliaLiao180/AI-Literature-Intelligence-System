from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from literature_intelligence.pipeline.codex_mvp_preview import (
    _validate_analysis,
    _validate_classification,
    _validate_quality,
    _validate_report,
)
from literature_intelligence.pipeline.static_site import (
    _build_archives,
    _electronic_publication_date,
    generate_site,
)


def _read(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _analysis(item: dict[str, Any]) -> dict[str, Any]:
    return {
        "schema_version": "1.0",
        "study_type": "other",
        "evidence_level": None,
        "background": item["background"],
        "objective": item["objective"],
        "methods": {
            "design": item["design"],
            "intervention": None,
            "comparator": None,
            "duration": None,
        },
        "sample": {
            "size": None,
            "population": "理论或辨治框架探讨；无本研究自身临床样本。",
            "species": "不适用（理论研究）",
        },
        "key_findings": [
            {
                "finding_id": f"finding_{index}",
                "claim": claim,
                "evidence": [
                    {"section_id": "abstract", "quote": quote, "support_level": "direct"}
                ],
                "certainty": "reported",
            }
            for index, (claim, quote) in enumerate(item["findings"], start=1)
        ],
        "limitations": [
            {"text": text, "basis": "inferred"} for text in item["limitations"]
        ],
        "rd_implications": [
            {
                "text": text,
                "evidence_boundary": "理论文献整理所得的研发参考，不构成人体疗效或用药结论。",
            }
            for text in item["implications"]
        ],
        "confidence": 0.88 if item.get("content_warning") else 0.94,
        "warnings": [item["content_warning"]] if item.get("content_warning") else [],
        "needs_human_review": False,
    }


def _report(item: dict[str, Any]) -> dict[str, Any]:
    return {
        "schema_version": "1.0",
        "ai_title": item["ai_title"],
        "research_background": item["background"],
        "research_objective": item["objective"],
        "study_design": item["design"],
        "core_results": item["core_results"],
        "limitations": item["limitations"],
        "rd_implications": item["implications"],
        "source_links": item["source_links"],
        "confidence": 0.88 if item.get("content_warning") else 0.94,
        "warnings": [item["content_warning"]] if item.get("content_warning") else [],
        "needs_human_review": False,
    }


def _validate_item(item: dict[str, Any]) -> None:
    required = {
        "record_id", "title", "authors", "journal", "citation", "publication_date",
        "publication_date_precision", "identifiers", "source_database", "source_url",
        "source_links", "abstract", "ai_title", "background", "objective", "design",
        "core_results", "limitations", "implications", "findings",
    }
    missing = required - set(item)
    if missing:
        raise ValueError(f"{item.get('record_id')}: missing fields {sorted(missing)}")
    if item["source_url"] not in item["source_links"]:
        raise ValueError(f"{item['record_id']}: primary source URL is not listed")
    if not item["abstract"].strip() or len(item["findings"]) > 5:
        raise ValueError(f"{item['record_id']}: invalid source or finding count")
    task = {
        "paper_task_id": item["record_id"],
        "input_data": {
            "content_snapshot": {
                "sections": [{"section_id": "abstract", "text": item["abstract"]}]
            },
            "verified_source_links": item["source_links"],
            "domain_context": {
                "active_domains": [{"code": "cardiovascular_health", "name_zh": "心血管"}]
            },
        },
    }
    _validate_analysis(_analysis(item), task)
    classification = {
        "schema_version": "1.0",
        "classifications": [{
            "domain_code": "cardiovascular_health",
            "score": 1.0,
            "reason": "用户指定的心血管态靶专题文献，英文理论论文作为背景文献纳入。",
        }],
        "unclassified": False,
        "confidence": 1.0,
        "warnings": [],
        "needs_human_review": False,
    }
    _validate_classification(classification, task)
    _validate_report(_report(item), task)
    quality = {
        "schema_version": "1.0",
        "decision": "pass",
        "quality_score": 0.9 if item.get("content_warning") else 0.96,
        "issues": [],
        "confidence": 0.96,
        "warnings": [item["content_warning"]] if item.get("content_warning") else [],
        "needs_human_review": False,
    }
    _validate_quality(quality, item["record_id"])


def _to_site_paper(item: dict[str, Any], paper_id: int, batch_id: str, edition_date: str) -> dict[str, Any]:
    _validate_item(item)
    publication_date_metadata = {
        "normalized_date": item["publication_date"],
        "precision": item["publication_date_precision"],
        "source_path": "verified publisher or index record",
        "raw_issue_date": {"citation": item["citation"]},
        "publication_model": "curated_record",
        "citation_status": "verified",
        "article_dates": [],
        "history_dates": [],
        "is_future_date": False,
        "warnings": [],
    }
    electronic_date = _electronic_publication_date(publication_date_metadata)
    return {
        "paper_id": paper_id,
        "paper_task_id": item["record_id"],
        "title": item["title"],
        "ai_title": item["ai_title"],
        "authors": [{"name": name, "orcid": None, "affiliation": None} for name in item["authors"]],
        "journal": item["journal"],
        "journal_metric": {
            "canonical_name": item["journal"], "impact_factor": None,
            "metric_year": None, "source_name": None, "source_url": None,
        },
        "publication_date": item["publication_date"],
        "publication_date_precision": item["publication_date_precision"],
        "publication_date_metadata": publication_date_metadata,
        "epub_date": electronic_date["value"],
        "epub_date_precision": electronic_date["precision"],
        "source_database": item["source_database"],
        "article_type": "theoretical_review",
        "identifiers": item["identifiers"],
        "verified_source_links": item["source_links"],
        "domain_codes": ["cardiovascular_health"],
        "analysis": _analysis(item),
        "report": _report(item),
        "quality_gate": {
            "schema_version": "1.0", "decision": "pass",
            "quality_score": 0.9 if item.get("content_warning") else 0.96,
            "issues": [], "confidence": 0.96,
            "warnings": [item["content_warning"]] if item.get("content_warning") else [],
            "needs_human_review": False,
        },
        "publication_batch_ids": [batch_id],
        "latest_edition_date": edition_date,
        "citation": item["citation"],
        "collection_memberships": [],
        "curated_content": True,
    }


def merge_curated_collection(existing_path: Path, collection_path: Path) -> dict[str, Any]:
    data = _read(existing_path)
    collection = _read(collection_path)
    if collection.get("schema_version") != "1.0":
        raise ValueError("unsupported curated collection schema")
    batch_id = collection["batch_id"]
    if any(batch["batch_id"] == batch_id for batch in data.get("batches", [])):
        raise ValueError(f"curated batch already exists: {batch_id}")
    items = collection["papers"]
    if len(items) != 10 or len({item["record_id"] for item in items}) != 10:
        raise ValueError("this curated batch must contain ten unique records")
    if data["publication_status"] != "published":
        raise ValueError("curated publication merge requires a confirmed published base")
    next_id = max(paper["paper_id"] for paper in data["papers"]) + 1
    new_papers = [
        _to_site_paper(item, next_id + index, batch_id, collection["edition_date"])
        for index, item in enumerate(items)
    ]
    data["papers"].extend(new_papers)
    data["papers"].sort(key=lambda row: (row["publication_date"] or "", row["paper_id"]), reverse=True)
    for domain in data["domains"]:
        domain["paper_ids"] = [
            paper["paper_id"] for paper in data["papers"]
            if domain["code"] in paper["domain_codes"]
        ]
        domain["paper_count"] = len(domain["paper_ids"])
        if domain["code"] == collection["domain_code"]:
            domain["status"] = "manual_curation"
    batch = {
        "batch_id": batch_id,
        "edition_date": collection["edition_date"],
        "edition_type": collection["edition_type"],
        "title": collection["title"],
        "status": "published",
        "paper_ids": [paper["paper_id"] for paper in new_papers],
        "paper_count": len(new_papers),
    }
    data["batches"].insert(0, batch)
    data["archives"] = _build_archives(data["batches"], data["papers"], data["domains"])
    data["batch_id"] = batch_id
    data["latest_edition_date"] = collection["edition_date"]
    data["generated_at"] = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    data["data_mode"] = "cumulative_mixed_sources"
    data["summary"]["retrieved"] += len(new_papers)
    data["summary"]["included"] += len(new_papers)
    data["summary"]["quality_pass"] += len(new_papers)
    data["sources"]["publication_batch_count"] = len(data["batches"])
    data["sources"].setdefault("curated_collections", []).append({
        "batch_id": batch_id,
        "path": collection_path.as_posix(),
        "sha256": _sha256(collection_path),
        "selection": collection["selection"],
        "publication_confirmation": collection["publication_confirmation"],
        "content_scope": "公开题录与摘要；所有核心发现均保留逐字证据。",
    })
    return data


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate and publish a human-confirmed curated literature collection.")
    parser.add_argument("--existing-site-data", type=Path, default=Path("site/data/site-data.json"))
    parser.add_argument("--collection", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    data = merge_curated_collection(args.existing_site_data, args.collection)
    result = generate_site(data, args.output_dir)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
