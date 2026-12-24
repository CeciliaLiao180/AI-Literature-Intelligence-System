import json
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parents[2]
data_path = root / "data/candidate_runs/2026-12-24_revised_selection.json"
data = json.loads(data_path.read_text(encoding="utf-8"))
search = json.loads((root / "data/previews/revised_candidate_search.json").read_text(encoding="utf-8"))
records = {r["pmid"]: r for result in search.values() for r in result["records"]}
content = {
    "42831899": {
        "domain_code": "weight_management", "primary_route": "entry_4_regional_adipose",
        "zh_title": "内脏脂肪内源性大麻素过度生成与人和小鼠的胰岛素抵抗及组织功能障碍相关",
        "study_design": "肥胖小鼠及人体内脏／皮下脂肪配对样本的离体培养研究，结合药理调节、CB1受体敲除小鼠和跨物种转录组分析；摘要未报告人体样本量。",
        "zh_summary": "人体内脏脂肪生成2-AG的基础水平为皮下脂肪的1.9倍。单纯肥胖未显著增加任一脂肪库的内源性大麻素分泌；合并2型糖尿病时，内脏脂肪2-AG和AEA生成分别增加1.7倍和1.8倍，而皮下脂肪基本不受影响。内脏脂肪AEA生成与HbA1c和空腹血糖呈正相关，跨物种转录组提示胰岛素抵抗及严重脂肪细胞代谢失调可能较脂肪量本身更关键。",
        "evidence_boundary": "人体结果来自离体脂肪组织，样本量未在摘要中报告，关联不等于临床因果；不能直接提出抑制该通路即可治疗肥胖或糖尿病。",
    },
    "43110340": {
        "domain_code": "weight_management", "primary_route": "entry_4_regional_adipose",
        "zh_title": "代谢与减重手术中的单细胞及新兴空间组学研究：范围综述",
        "study_design": "范围综述，梳理代谢与减重手术后胃肠、胰岛、肝脏、脂肪、肾脏和免疫细胞的单细胞、单核及空间组学证据，区分人体配对观察、动物干预和探索性结果。",
        "zh_summary": "人体研究报道了皮下脂肪重塑等术后变化，动物研究提供了较多细胞机制证据。现有结果尚不能确立统一且手术特异的细胞反应程序，多数器官研究缺少匹配良好的非手术对照。作者提出早期代谢适应、中期免疫清除与组织重建、后期术后稳态的工作性综合，但强调这不是固定的生物学时序。",
        "evidence_boundary": "属于异质性证据的综合，不是新的临床试验；术后细胞状态是候选组织反应标志物，尚不能作为术前疗效预测指标。",
    },
    "43021973": {
        "domain_code": "musculoskeletal_health", "primary_route": "entry_2_microbiome_mechanism",
        "zh_title": "耐受性树突状细胞通过黏膜免疫—肠道菌群—丁酸轴减轻胶原诱导性关节炎",
        "study_design": "胶原诱导性关节炎大鼠实验，结合抗生素菌群清除、粪菌移植、肠屏障与免疫指标、16S测序、血清短链脂肪酸检测及丁酸钠补充。",
        "zh_summary": "耐受性树突状细胞减轻足爪肿胀、关节炎评分和踝关节病理；抗生素清除菌群后相关改善未达到统计学显著，而来自治疗供体的粪菌移植可部分转移保护作用。治疗还增加结肠ZO-1和occludin表达、调节Treg/Th17平衡并提高血清丁酸，丁酸钠可部分复现保护表型。",
        "evidence_boundary": "为大鼠实验，粪菌移植仅部分转移保护作用；16S功能结果包含预测成分，不能据此推断人体细胞治疗或补丁酸的疗效。",
    },
    "43159981": {
        "domain_code": "musculoskeletal_health", "primary_route": "entry_2_microbiome_mechanism",
        "zh_title": "搜风散结方通过黄芪甲苷介导的约氏乳杆菌—L-色氨酸—MDSC调控网络缓解类风湿关节炎",
        "study_design": "类风湿关节炎患者与模型小鼠菌群特征比较，结合16S测序、代谢组、菌株及黄芪甲苷干预和体内外免疫细胞机制实验。",
        "zh_summary": "研究在患者和胶原诱导性关节炎小鼠中观察到相似菌群失调。搜风散结方改善模型小鼠菌群多样性并减轻足爪肿胀、骨侵蚀和软骨损伤；约氏乳杆菌补充减轻炎症、调节Th17/Treg并保护关节结构。研究进一步提出黄芪甲苷提高约氏乳杆菌丰度，经L-色氨酸及H3K27ac–RelA通路影响MDSC促炎表型，联合干预作用增强。",
        "evidence_boundary": "人体部分用于菌群特征比较，干预疗效主要来自动物和细胞实验；复方的人体疗效、菌株特异性及MDSC机制均需独立验证。",
    },
}
accepted = {"43085701", "42785535", "42386282"}
for item in data["items"]:
    if item["pmid"] in accepted:
        item["review_status"] = "published_confirmed"
        item["publication_batch_id"] = "confirmed-entry-additions-20261224"
data["rejected_previous_pmids"].update({
    "43095832": "用户于2026-12-24第二轮复核时要求删除",
    "42839869": "用户于2026-12-24第二轮复核时要求删除",
})
data["items"] = [item for item in data["items"] if item["pmid"] not in {"43095832", "42839869"}]
for pmid, item in content.items():
    if any(existing["pmid"] == pmid for existing in data["items"]):
        raise ValueError(f"duplicate candidate: {pmid}")
    record = records[pmid]
    data["items"].append({
        "domain_code": item["domain_code"], "primary_route": item["primary_route"],
        "matched_routes": [route for route, result in search.items() if any(r["pmid"] == pmid for r in result["records"])],
        "candidate_domains": [item["domain_code"]], "review_status": "supplemental_candidate", "review_round": 2,
        "pmid": pmid, "doi_url": f"https://doi.org/{record['doi']}", "pubmed_url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", "record": record,
        "selection_note": "第二轮按用户指定入口原检索式补充，仅供候选审阅，不计入正式配额。",
        "search_window": {"mindate": "2025/12/24", "maxdate": "2026/12/24", "datetype": "pdat", "sort": "pub date"},
    })
data["total"] = len(data["items"])
data["second_round"] = {"new_candidate_pmids": list(content), "accepted_published_pmids": sorted(accepted), "deleted_pmids": ["43095832", "42839869"]}
data_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

def card(pmid, item):
    r = records[pmid]
    return f'''<article><span class="badge">第二轮新增 · 待您确认</span><div class="meta">PMID {pmid} · {escape(r['journal'])}</div><h3>{escape(item['zh_title'])}</h3><p><strong>研究设计：</strong>{escape(item['study_design'])}</p><p><strong>核心内容：</strong>{escape(item['zh_summary'])}</p><p class="boundary"><strong>证据边界：</strong>{escape(item['evidence_boundary'])}</p><details><summary>查看英文原始标题</summary><p>{escape(r['title'])}</p></details><a href="https://pubmed.ncbi.nlm.nih.gov/{pmid}/" target="_blank" rel="noopener">PubMed原始摘要 →</a> · <a href="https://doi.org/{escape(r['doi'])}" target="_blank" rel="noopener">DOI</a></article>'''

weight = "".join(card(pmid, content[pmid]) for pmid in ("42831899", "43110340"))
muscle = "".join(card(pmid, content[pmid]) for pmid in ("43021973", "43159981"))
html = f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>第二轮候选文献审阅 · 科研文献速递</title><style>:root{{--ink:#172c27;--paper:#f4f1e9;--accent:#b84a32;--muted:#68766f}}body{{margin:0;background:var(--paper);color:var(--ink);font:16px/1.75 system-ui,"Microsoft YaHei",sans-serif}}main{{max-width:1000px;margin:auto;padding:48px 24px}}header{{border-bottom:3px solid var(--ink);padding-bottom:28px}}h1{{font-size:38px;margin:8px 0}}h2{{font-size:28px;margin-top:42px;border-left:4px solid var(--accent);padding-left:12px}}h3{{font-size:21px;line-height:1.5;margin:8px 0 14px}}article{{background:#fff;padding:22px 24px;margin:16px 0;border:1px solid #d8ddd7;border-left:4px solid #2d7462}}.notice{{background:#fff4cf;border:1px solid #d5b967;padding:16px 20px}}.confirmed{{background:#e8eee9;padding:14px 18px}}.meta{{color:var(--muted);font-size:13px}}.badge{{display:inline-block;background:#e3f0e9;color:#205e50;padding:1px 9px;font-size:12px}}.boundary{{background:#f5f3eb;padding:10px 12px}}details{{font-size:13px;color:var(--muted)}}a{{color:#205e50;font-size:14px}}@media(max-width:650px){{main{{padding:28px 18px}}h1{{font-size:30px}}article{{padding:16px}}}}</style></head><body><main><header><small>CANDIDATE REVIEW · ROUND 2 · 2026-12-24</small><h1>第二轮中文候选文献审阅</h1><p>体型管理入口四 2 篇 · 肌骨关节入口二 2 篇</p></header><p class="notice"><strong>仅供筛选确认，尚未发布。</strong> 本轮4篇均来自指定入口原检索式，已核对PubMed题录及摘要。您未认可的文献不会自动加入正式页面。</p><p class="confirmed"><strong>上一轮已处理：</strong>槲皮素、老鹳草素、膝／髋骨关节炎3篇已加入正式网页；GLP-1人体交叉试验和中国类风湿关节炎菌群研究2篇已按要求删除。</p><h2>体型管理｜入口四：局部脂肪分布的分子靶点与调控机制</h2>{weight}<h2>肌骨关节｜入口二：肠道菌群相关作用机制</h2>{muscle}</main></body></html>'''
out = root / "data/previews/review/2026-12-24-candidates-round-2/index.html"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(html, encoding="utf-8")
print(json.dumps({"new_candidates": list(content), "preview": out.as_posix()}, ensure_ascii=False, indent=2))
