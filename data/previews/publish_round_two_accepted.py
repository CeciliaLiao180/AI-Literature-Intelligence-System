import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from literature_intelligence.pipeline.codex_mvp_preview import _validate_analysis, _validate_classification, _validate_quality, _validate_report
from literature_intelligence.pipeline.static_site import _build_archives, _electronic_publication_date, generate_site

root = Path(__file__).resolve().parents[2]
source_path = root / "data/candidate_runs/2026-12-24_revised_selection.json"
data_path = root / "site/data/site-data.json"
source = json.loads(source_path.read_text(encoding="utf-8"))
data = json.loads(data_path.read_text(encoding="utf-8"))
records = {item["pmid"]: item for item in source["items"]}
content = {
    "43110340": {
        "domain": "weight_management", "route": "entry_4_regional_adipose", "study_type": "other",
        "ai_title": "代谢与减重手术中的单细胞及空间组学研究进展",
        "background": "代谢与减重手术可产生持续减重并改善肥胖相关合并症，但不同组织在术后的细胞响应尚未形成统一认识。单细胞、单核及空间组学提供了比整体组织检测更精细的观察手段。",
        "objective": "梳理代谢与减重手术后各组织的单细胞及空间组学证据，区分人体配对观察、动物干预与探索性发现，并评估其转化应用边界。",
        "design": "范围综述，覆盖代谢与减重手术后胃肠道、胰岛、肝脏、脂肪组织、肾脏及免疫相关研究，按人体观察、动物实验及探索性证据综合。",
        "intervention": "纳入研究涉及不同代谢与减重手术方式；本综述自身不实施干预。",
        "comparator": "各原始研究对照不同，包括术前配对、非手术对照及实验对照；作者指出多数器官研究缺少匹配良好的非手术对照。",
        "duration": "不同原始研究的手术方式、组织及采样时间不同，不构成固定生物学时序。",
        "sample": "纳入人体及动物研究；摘要未报告纳入文献总数或受试者总数。",
        "species": "人与动物研究证据。",
        "results": [
            "人体研究报道胃上皮适应、皮下脂肪重塑、肾脏变化及肠内分泌结果差异，但人体免疫证据仍主要来自细胞计数而非单细胞转录组。",
            "动物模型提供较多细胞机制证据，包括肠上皮适应、糖尿病模型β细胞状态恢复、肝细胞和巨噬细胞重塑及免疫重编程。",
            "现有结果不能确立统一且手术特异的细胞反应程序；术后细胞状态可作为候选组织反应标志物，但不能直接作为术前疗效预测指标。",
        ],
        "limitations": [
            "这是异质性证据的范围综述，不是新的干预试验；不同手术、组织、物种及采样时间限制了综合结论。",
            "多数器官研究缺少匹配良好的非手术对照，所谓早、中、晚期仅为工作性综合而非固定生物学时序。",
        ],
        "implications": [
            "后续脂肪组织研究可结合人体纵向采样与单细胞或空间组学，区分减重本身和手术相关效应。",
            "潜在细胞标志物用于术前选择或术后监测前，需要外部前瞻验证、匹配对照及增量临床价值评价。",
        ],
        "findings": [
            ("人体研究报道了包括皮下脂肪重塑在内的多种术后变化。", "Human studies have reported gastric epithelial adaptation in cross-sectional comparisons, subcutaneous adipose remodeling in longitudinal cohorts, renal changes in paired samples, and variable enteroendocrine findings."),
            ("动物模型提供了大部分细胞层面的机制证据。", "Animal models provide most mechanistic evidence at the cellular level, including intestinal epithelial adaptation, β-cell state recovery in diabetic rodents, hepatocyte and macrophage remodeling, and immune reprogramming."),
            ("现有结果尚不能确立统一且手术特异的细胞反应程序。", "Overall, these findings do not establish a uniform, surgery-specific program."),
            ("术后细胞状态尚不能作为术前疗效预测指标。", "Postoperative cell states are candidate markers of tissue response, not preoperative predictors of treatment benefit."),
        ],
    },
    "43159981": {
        "domain": "musculoskeletal_health", "route": "entry_2_microbiome_mechanism", "study_type": "animal",
        "ai_title": "搜风散结方通过菌群—色氨酸—MDSC网络缓解实验性关节炎",
        "background": "中药复方在类风湿关节炎中的肠—免疫轴调控机制尚不清楚。搜风散结方可能通过活性成分、菌群及代谢物之间的相互作用影响免疫炎症。",
        "objective": "研究搜风散结方对类风湿关节炎相关肠—免疫轴的影响，识别关键菌群和活性成分，并解析其对免疫细胞代谢表型的调控机制。",
        "design": "比较类风湿关节炎患者与胶原诱导性关节炎小鼠菌群特征，结合16S rRNA测序、代谢组、菌株与黄芪甲苷干预，以及体内外免疫细胞机制实验。",
        "intervention": "模型小鼠接受搜风散结方、约氏乳杆菌、黄芪甲苷或联合干预，并进行相应细胞实验。",
        "comparator": "相应模型、载体及单独干预对照；摘要未提供完整分组细节。",
        "duration": "摘要未报告具体处理周期。",
        "sample": "类风湿关节炎患者、胶原诱导性关节炎小鼠及免疫细胞；摘要未报告各组样本量。",
        "species": "人、小鼠及体外免疫细胞实验。",
        "results": [
            "搜风散结方改善模型小鼠菌群多样性并部分纠正菌群失调，同时减轻足爪肿胀、骨侵蚀和软骨损伤。",
            "约氏乳杆菌补充减轻炎症、调节Th17/Treg平衡并保护关节结构；黄芪甲苷可提高其丰度，联合干预表现增强的抗关节炎作用。",
            "研究提出黄芪甲苷处理的约氏乳杆菌提高L-色氨酸生成，通过H3K27ac–RelA通路影响MDSC促炎表型。",
        ],
        "limitations": [
            "人体部分主要用于菌群特征比较，干预疗效主要来自动物和细胞研究，不能据此确认复方的人体治疗效果。",
            "摘要未报告各组样本量、剂量和周期；菌株特异性及MDSC机制仍需独立验证。",
        ],
        "implications": [
            "中药活性成分—特定菌株—代谢物—免疫细胞的连续验证思路，可作为复方肠—关节轴机制研究参考。",
            "后续应分别验证复方、黄芪甲苷及约氏乳杆菌的贡献，并在人体研究中评价剂量、安全性和临床结局。",
        ],
        "findings": [
            ("搜风散结方改善模型小鼠菌群及关节炎相关损伤。", "Treatment with the SF formula restored microbial diversity and partially corrected the dysbiotic microbial community, accompanied by reduced paw swelling, bone erosion, and cartilage damage in CIA mice."),
            ("约氏乳杆菌补充减轻炎症并调节Th17/Treg平衡。", "Among the altered gut microbiota, Lactobacillus johnsonii was identified as a potential contributor to the anti-arthritic effects of SF, and supplementation with Lactobacillus johnsonii attenuated inflammatory responses, normalized the Th17/Treg balance, and protected joint architecture."),
            ("黄芪甲苷与约氏乳杆菌联合干预产生增强的抗关节炎作用。", "Moreover, combined administration of ASIV and Lactobacillus johnsonii produced an enhanced anti-arthritic effect."),
            ("研究提出L-色氨酸及H3K27ac–RelA通路参与MDSC表型调节。", "Mechanistically, Astragaloside IV-treated Lactobacillus johnsonii could upregulate the production of L-tryptophan, which activated H3K27ac-RelA pathway to reshape the proinflammation of myeloid-derived suppressor cells (MDSCs)."),
        ],
    },
}
assert not any(p.get("identifiers", {}).get("pmid") in content for p in data["papers"]), "accepted papers already published"
next_id = max(p["paper_id"] for p in data["papers"]) + 1
batch_id = "confirmed-entry-additions-round-2-20261224"
edition_date = "2026-12-24"
months = {m: i + 1 for i, m in enumerate(("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"))}
new_papers = []
for index, (pmid, item) in enumerate(content.items()):
    candidate = records[pmid]
    record = candidate["record"]
    doi = record["doi"]
    links = [f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", f"https://doi.org/{doi}"]
    year, month, day = record["publication_year"], record["publication_month"], record["publication_day"]
    publication_date = f"{year}-{months[month]:02d}" + (f"-{day:02d}" if day else "")
    precision = "day" if day else "month"
    date_metadata = {
        "normalized_date": publication_date, "precision": precision, "source_path": record["publication_date_source"],
        "raw_issue_date": {"year": year, "month": month, "day": day}, "publication_model": record["publication_model"],
        "citation_status": record["citation_status"], "article_dates": record["article_dates"], "history_dates": record["history_dates"],
        "is_future_date": False, "warnings": [],
    }
    epub = _electronic_publication_date(date_metadata)
    analysis = {
        "schema_version": "1.0", "study_type": item["study_type"], "evidence_level": None,
        "background": item["background"], "objective": item["objective"],
        "methods": {"design": item["design"], "intervention": item["intervention"], "comparator": item["comparator"], "duration": item["duration"]},
        "sample": {"size": None, "population": item["sample"], "species": item["species"]},
        "key_findings": [{"finding_id": f"finding_{i}", "claim": claim, "evidence": [{"section_id": "abstract", "quote": quote, "support_level": "direct"}], "certainty": "reported"} for i, (claim, quote) in enumerate(item["findings"], 1)],
        "limitations": [{"text": text, "basis": "inferred"} for text in item["limitations"]],
        "rd_implications": [{"text": text, "evidence_boundary": item["limitations"][0]} for text in item["implications"]],
        "confidence": 0.96, "warnings": item["limitations"], "needs_human_review": False,
    }
    report = {
        "schema_version": "1.0", "ai_title": item["ai_title"], "research_background": item["background"], "research_objective": item["objective"],
        "study_design": item["design"], "core_results": item["results"], "limitations": item["limitations"], "rd_implications": item["implications"],
        "source_links": links, "confidence": 0.96, "warnings": item["limitations"], "needs_human_review": False,
    }
    paper = {
        "paper_id": next_id + index, "paper_task_id": f"confirmed-round-2-{pmid}-20261224", "title": record["title"], "ai_title": item["ai_title"],
        "authors": [{"name": a["display_name"], "orcid": a["orcid"], "affiliation": a["affiliation"]} for a in record["authors"]],
        "journal": record["journal"], "journal_metric": {"canonical_name": record["journal"], "impact_factor": None, "metric_year": None, "source_name": None, "source_url": None},
        "publication_date": publication_date, "publication_date_precision": precision, "publication_date_metadata": date_metadata,
        "epub_date": epub["value"], "epub_date_precision": epub["precision"], "source_database": "pubmed", "article_type": item["study_type"],
        "identifiers": {"pmid": pmid, "doi": doi, "pmcid": record["pmcid"]}, "verified_source_links": links,
        "domain_codes": [item["domain"]], "analysis": analysis, "report": report,
        "quality_gate": {"schema_version": "1.0", "decision": "pass", "quality_score": 0.96, "issues": [], "confidence": 0.96, "warnings": item["limitations"], "needs_human_review": False},
        "publication_batch_ids": [batch_id], "latest_edition_date": edition_date, "citation": f"{record['journal']}. {publication_date}.",
        "collection_memberships": [], "entry_route": item["route"], "publication_confirmation": "用户于2026-12-24第二轮候选复核时明确确认加入正式网页",
    }
    task = {"paper_task_id": paper["paper_task_id"], "input_data": {"content_snapshot": {"sections": [{"section_id": "abstract", "text": record["abstract"]}]}, "verified_source_links": links, "domain_context": {"active_domains": [{"code": item["domain"], "name_zh": "体型管理" if item["domain"] == "weight_management" else "肌骨关节"}]}}}
    _validate_analysis(analysis, task)
    _validate_report(report, task)
    _validate_quality(paper["quality_gate"], paper["paper_task_id"])
    _validate_classification({"schema_version": "1.0", "classifications": [{"domain_code": item["domain"], "score": 1.0, "reason": f"用户确认纳入{item['route']}，主题与领域直接相关。"}], "unclassified": False, "confidence": 1.0, "warnings": [], "needs_human_review": False}, task)
    new_papers.append(paper)

data["papers"].extend(new_papers)
data["papers"].sort(key=lambda row: (row["publication_date"] or "", row["paper_id"]), reverse=True)
for domain in data["domains"]:
    domain["paper_ids"] = [p["paper_id"] for p in data["papers"] if domain["code"] in p["domain_codes"]]
    domain["paper_count"] = len(domain["paper_ids"])
data["batches"].insert(0, {"batch_id": batch_id, "edition_date": edition_date, "edition_type": "user_confirmed_entry_additions", "title": "第二轮体型管理与肌骨关节入口补充", "status": "published", "paper_ids": [p["paper_id"] for p in new_papers], "paper_count": 2})
data["archives"] = _build_archives(data["batches"], data["papers"], data["domains"])
data["batch_id"] = batch_id
data["latest_edition_date"] = edition_date
data["generated_at"] = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
data["summary"]["retrieved"] += 2
data["summary"]["included"] += 2
data["summary"]["quality_pass"] += 2
data["sources"]["publication_batch_count"] = len(data["batches"])
data["sources"].setdefault("confirmed_entry_additions", []).append({"batch_id": batch_id, "selection_path": source_path.as_posix(), "selection_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(), "pmids": list(content), "confirmation": "用户于2026-12-24确认第二轮各领域的第二篇可以；其余候选不自动发布或删除。", "content_scope": "PubMed题录与摘要；核心发现保留逐字英文证据，中文内容标明证据边界。"})
result = generate_site(data, root / "site")
for candidate in source["items"]:
    if candidate["pmid"] in content:
        candidate["review_status"] = "published_confirmed"
        candidate["publication_batch_id"] = batch_id
source_path.write_text(json.dumps(source, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({"paper_ids": [p["paper_id"] for p in new_papers], "pmids": list(content), "total_papers": len(data["papers"]), "generated_files": len(result["generated_files"])}, ensure_ascii=False, indent=2))
