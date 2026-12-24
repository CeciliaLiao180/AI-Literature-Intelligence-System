import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from literature_intelligence.pipeline.codex_mvp_preview import _validate_analysis, _validate_classification, _validate_quality, _validate_report
from literature_intelligence.pipeline.static_site import _build_archives, _electronic_publication_date, generate_site

root = Path(__file__).resolve().parents[2]
source_path = root / "data/candidate_runs/2026-12-24_revised_selection.json"
site_path = root / "site/data/site-data.json"
source = json.loads(source_path.read_text(encoding="utf-8"))
data = json.loads(site_path.read_text(encoding="utf-8"))
records = {item["pmid"]: item for item in source["items"]}
content = {
    "43085701": {
        "domain": "weight_management", "route": "entry_3_adipose_energy_targets", "study_type": "animal", "ai_title": "槲皮素通过COX2–PGE2–EP4信号促进脂肪产热",
        "background": "激活脂肪组织产热可增加能量消耗，是肥胖及代谢稳态研究的重要方向。槲皮素具有代谢调节作用，但其脂肪产热的细胞机制仍需明确。",
        "objective": "评价槲皮素对脂肪组织产热及糖脂代谢的影响，重点验证脂肪细胞COX2依赖性前列腺素信号的作用。",
        "design": "冷暴露及高脂饮食小鼠、分化棕色脂肪细胞和3T3-L1细胞实验，结合蛋白组学、分子模拟、基因敲低、药理抑制及脂肪细胞特异性Cox2敲除。",
        "intervention": "小鼠槲皮素处理及冷暴露或高脂饮食；细胞槲皮素处理，并行Cox2敲低或EP4抑制。",
        "comparator": "相应未处理、载体或基因／药理对照。",
        "duration": "摘要未报告具体处理周期。",
        "sample": "高脂饮食或冷暴露小鼠及脂肪细胞；摘要未报告每组样本量。",
        "species": "小鼠；小鼠来源脂肪细胞。",
        "results": [
            "槲皮素处理增强冷暴露小鼠的冷耐受、氧耗和脂肪产热，并上调UCP1等产热相关基因。",
            "在高脂饮食小鼠中，槲皮素减少体重增长和脂肪量，改善血脂、肝脂质、糖耐量及胰岛素敏感性。",
            "机制结果支持脂肪细胞COX2–PGE2–EP4–cAMP–PKA信号参与UCP1相关产热程序。",
        ],
        "limitations": [
            "证据主要来自小鼠和细胞实验，不能直接推断人体口服槲皮素的减重效果或安全性。",
            "作者指出，高脂饮食条件下脂肪细胞COX2的必要性以及EP4、PKA的具体作用仍需进一步确定。",
        ],
        "implications": [
            "COX2依赖性前列腺素信号可作为天然产物调节脂肪产热的机制研究线索。",
            "后续研发应分别验证人体有效暴露、产热效应和长期安全性，不能将动物产热结果直接转化为产品功效。",
        ],
        "findings": [
            ("槲皮素增强小鼠冷耐受、氧耗和脂肪产热。", "Intraperitoneal administration of quercetin enhanced cold tolerance and elevated oxygen consumption, carbon dioxide production, and thermogenesis in mice subjected to cold exposure."),
            ("槲皮素改善高脂饮食小鼠的肥胖及糖脂代谢指标。", "In mice maintained on a high-fat diet, quercetin treatment mitigated body weight gain and adiposity, reduced circulating and hepatic lipid concentrations, and improved glucose tolerance and insulin sensitivity."),
            ("COX2依赖性PGE2–EP4–cAMP–PKA信号参与槲皮素相关产热反应。", "These findings support a model in which adipocyte COX2-dependent PGE2-EP4-cAMP-PKA signaling contributes to quercetin-induced activation of a UCP1-associated thermogenic program."),
        ],
    },
    "42785535": {
        "domain": "weight_management", "route": "entry_4_regional_adipose", "study_type": "animal", "ai_title": "老鹳草素通过cAMP–LKB1–AMPK信号减轻小鼠内脏脂肪扩张",
        "background": "内脏脂肪病理性扩张与肥胖相关代谢异常密切相关。老鹳草素已有血脂和胰岛素抵抗研究基础，但其对内脏脂肪代谢功能的作用尚不明确。",
        "objective": "评价老鹳草素对高脂饮食小鼠内脏脂肪扩张的影响，并分析β肾上腺素能受体相关cAMP–LKB1–AMPK信号及脂质代谢重塑。",
        "design": "高脂饮食小鼠及3T3-L1脂肪细胞实验，采用micro-CT、组织学、免疫染色、qPCR、Western blot、游离脂肪酸谱及普萘洛尔阻断验证。",
        "intervention": "高脂饮食小鼠接受老鹳草素；3T3-L1脂肪细胞接受老鹳草素及相应通路阻断处理。",
        "comparator": "相应高脂饮食、载体或普萘洛尔阻断对照。",
        "duration": "摘要未报告具体处理周期。",
        "sample": "高脂饮食小鼠和3T3-L1脂肪细胞；摘要未报告每组样本量。",
        "species": "小鼠；小鼠来源脂肪细胞。",
        "results": [
            "老鹳草素在不影响摄食量的情况下减少小鼠体重增长和内脏脂肪扩张，并减轻脂肪细胞肥大及炎症。",
            "处理抑制SREBP-1/FAS相关脂质生成，增强PGC-1α/ATGL相关脂解，并部分改善循环游离脂肪酸谱。",
            "普萘洛尔逆转老鹳草素相关cAMP积累、LKB1–AMPK激活和内脏脂肪代谢重塑。",
        ],
        "limitations": [
            "研究限于小鼠和脂肪细胞，尚不能据此推断人体腹型肥胖的治疗效果。",
            "β受体相关通路主要由药理阻断支持，人体有效暴露和长期安全性仍待验证。",
        ],
        "implications": [
            "内脏脂肪脂质生成与脂解的联合重塑可作为天然产物作用评价的研究框架。",
            "后续研究应区分局部脂肪效应与全身能量平衡变化，并进行独立和人体验证。",
        ],
        "findings": [
            ("老鹳草素减轻高脂饮食小鼠内脏脂肪扩张且不显著影响摄食量。", "Geraniin markedly attenuated body weight gain and pathological VAT expansion in HFD-fed mice without affecting food intake."),
            ("老鹳草素调节内脏脂肪脂质生成及脂解相关程序。", "Mechanistically, geraniin suppressed the SREBP-1/FAS-associated lipogenic program while enhancing PGC-1α/ATGL-associated lipolytic program."),
            ("普萘洛尔可逆转相关信号及内脏脂肪代谢重塑。", "Importantly, propranolol reversed geraniin-induced cAMP accumulation and LKB1-AMPK activation, as well as lipid metabolic remodeling in VAT."),
        ],
    },
    "42386282": {
        "domain": "musculoskeletal_health", "route": "entry_1_gut_joint_association", "study_type": "observational", "ai_title": "膝与髋骨关节炎具有不同的肠道菌群和代谢组特征",
        "background": "肠道菌群可能参与骨关节炎发生发展，但膝与髋骨关节炎是否具有不同的菌群及代谢特征仍需研究。",
        "objective": "比较膝骨关节炎、髋骨关节炎及匹配对照的肠道菌群和血浆代谢组特征，探索关节部位特异的功能关联。",
        "design": "横断面观察性研究，粪便16S rRNA基因测序联合空腹血浆代谢组，采用多变量关联模型整合菌群与代谢物。",
        "intervention": "不适用；观察性采样与组学分析。",
        "comparator": "12名年龄、性别和BMI匹配的无骨关节炎对照，并进行膝与髋骨关节炎组间比较。",
        "duration": "单次横断面采样；摘要未报告随访。",
        "sample": "膝骨关节炎24人、髋骨关节炎24人、无骨关节炎对照12人，共60人。",
        "species": "人。",
        "results": [
            "髋骨关节炎组菌群α多样性低于对照，而三组β多样性无显著差异。",
            "多变量模型识别出膝骨关节炎对对照、髋骨关节炎对对照以及两种骨关节炎之间的差异菌类。",
            "差异菌类与多种血浆代谢物相关，涉及精氨酸合成、鞘脂代谢和叶酸一碳代谢等通路。",
        ],
        "limitations": [
            "样本量较小，且为横断面观察，无法判断菌群变化是骨关节炎的原因还是结果。",
            "代谢物区分能力为中等，候选菌群及代谢特征需要更大独立队列验证。",
        ],
        "implications": [
            "后续骨关节炎菌群研究可按受累关节部位分层，避免将膝与髋骨关节炎简单合并。",
            "候选菌群—代谢物组合仅适合提出机制假设，不应直接用于诊断或个体化干预。",
        ],
        "findings": [
            ("研究共纳入60名受试者并开展菌群与代谢组分析。", "Fecal and fasting plasma samples were collected from 24 participants with knee OA, 24 participants with hip OA, and 12 age-, sex-, and BMI-matched OA-free controls."),
            ("髋骨关节炎患者菌群α多样性低于对照。", "Patients with hip OA showed significantly lower α-diversity compared with controls (P < 0.05), whereas β-diversity did not differ among the groups."),
            ("膝与髋骨关节炎呈现共享和关节部位特异的菌群及代谢特征。", "Gut microbiome and metabolome signatures in knee OA and hip OA exhibited both shared and joint-specific features, suggesting distinct microbiome-driven mechanisms in OA pathogenesis."),
        ],
    },
}
assert set(content) == {"43085701", "42785535", "42386282"}
assert not any(p.get("identifiers", {}).get("pmid") in content for p in data["papers"])
next_id = max(p["paper_id"] for p in data["papers"]) + 1
batch_id = "confirmed-entry-additions-20261224"
edition_date = "2026-12-24"
new_papers = []
for index, (pmid, item) in enumerate(content.items()):
    candidate = records[pmid]
    record = candidate["record"]
    doi = record["doi"]
    links = [f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"] + ([f"https://doi.org/{doi}"] if doi else [])
    year, month, day = record["publication_year"], record["publication_month"], record["publication_day"]
    months = {m: i + 1 for i, m in enumerate(("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"))}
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
        "schema_version": "1.0", "ai_title": item["ai_title"],
        "research_background": item["background"], "research_objective": item["objective"], "study_design": item["design"],
        "core_results": item["results"], "limitations": item["limitations"], "rd_implications": item["implications"],
        "source_links": links, "confidence": 0.96, "warnings": item["limitations"], "needs_human_review": False,
    }
    paper = {
        "paper_id": next_id + index, "paper_task_id": f"confirmed-{pmid}-20261224", "title": record["title"], "ai_title": report["ai_title"],
        "authors": [{"name": a["display_name"], "orcid": a["orcid"], "affiliation": a["affiliation"]} for a in record["authors"]],
        "journal": record["journal"], "journal_metric": {"canonical_name": record["journal"], "impact_factor": None, "metric_year": None, "source_name": None, "source_url": None},
        "publication_date": publication_date, "publication_date_precision": precision, "publication_date_metadata": date_metadata,
        "epub_date": epub["value"], "epub_date_precision": epub["precision"], "source_database": "pubmed", "article_type": item["study_type"],
        "identifiers": {"pmid": pmid, "doi": doi, "pmcid": record["pmcid"]}, "verified_source_links": links,
        "domain_codes": [item["domain"]], "analysis": analysis, "report": report,
        "quality_gate": {"schema_version": "1.0", "decision": "pass", "quality_score": 0.96, "issues": [], "confidence": 0.96, "warnings": item["limitations"], "needs_human_review": False},
        "publication_batch_ids": [batch_id], "latest_edition_date": edition_date, "citation": f"{record['journal']}. {publication_date}.",
        "collection_memberships": [], "entry_route": item["route"], "publication_confirmation": "用户于2026-12-24明确确认加入正式网页",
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
    if domain["code"] in {v["domain"] for v in content.values()}:
        domain["status"] = "active"
data["batches"].insert(0, {"batch_id": batch_id, "edition_date": edition_date, "edition_type": "user_confirmed_entry_additions", "title": "体型管理与肌骨关节入口补充", "status": "published", "paper_ids": [p["paper_id"] for p in new_papers], "paper_count": 3})
data["archives"] = _build_archives(data["batches"], data["papers"], data["domains"])
data["batch_id"] = batch_id
data["latest_edition_date"] = edition_date
data["generated_at"] = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
data["data_mode"] = "cumulative_mixed_sources"
data["summary"]["retrieved"] += 3
data["summary"]["included"] += 3
data["summary"]["quality_pass"] += 3
data["sources"]["publication_batch_count"] = len(data["batches"])
data["sources"].setdefault("confirmed_entry_additions", []).append({"batch_id": batch_id, "selection_path": source_path.as_posix(), "selection_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(), "pmids": list(content), "confirmation": "用户于2026-12-24明确确认三篇加入正式网页；其他候选不自动发布。", "content_scope": "PubMed题录与摘要；核心发现保留逐字英文证据，中文内容标明证据边界。"})
result = generate_site(data, root / "site")
print(json.dumps({"paper_ids": [p["paper_id"] for p in new_papers], "pmids": list(content), "total_papers": len(data["papers"]), "generated_files": result["file_count"]}, ensure_ascii=False, indent=2))
