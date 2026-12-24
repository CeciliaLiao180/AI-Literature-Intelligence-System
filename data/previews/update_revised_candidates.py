import json
from collections import Counter
from html import escape
from pathlib import Path

from bs4 import BeautifulSoup

root = Path(__file__).resolve().parents[2]
data_path = root / "data/candidate_runs/2026-12-24_revised_selection.json"
data = json.loads(data_path.read_text(encoding="utf-8"))
search = json.loads((root / "data/previews/revised_candidate_search.json").read_text(encoding="utf-8"))
old_html = (root / "data/previews/review/2026-12-24-candidates/index.html").read_text(encoding="utf-8")

removed = {
    "41736436": "用户要求删除体型管理入口二原候选",
    "41717034": "用户要求删除体型管理入口二原候选",
    "42528510": "用户要求删除体型管理入口二原候选",
    "42044114": "用户要求删除体型管理入口二原候选",
    "42373645": "用户于2026-12-24复核后要求删除",
    "42151112": "用户于2026-12-24复核后要求删除",
}
new_content = {
    "42409346": {
        "domain_code": "weight_management", "primary_route": "entry_3_adipose_energy_targets",
        "zh_title": "桑叶来源紫云英苷改善高脂饮食小鼠的肥胖相关代谢紊乱：肝脏AMPK/PI3K/AKT信号的作用",
        "study_design": "高脂饮食小鼠干预，结合细胞热位移、药物亲和响应靶点稳定性、分子对接及AMPK药理抑制实验。",
        "zh_summary": "桑叶水提物及其中黄酮成分紫云英苷减少高脂饮食小鼠体重增长，改善血脂、糖耐量、胰岛素敏感性、肝脏脂质负担和炎症指标。紫云英苷表现出与AMPK结合的证据，并伴随肝脏AMPK及PI3K/AKT磷酸化增加；Compound C可削弱部分代谢获益，支持AMPK参与。",
        "evidence_boundary": "证据来自小鼠和体外机制实验，尚不能证明人体减重效果；直接靶标关系及下游信号仍需进一步确认。",
    },
    "43085701": {
        "domain_code": "weight_management", "primary_route": "entry_3_adipose_energy_targets",
        "zh_title": "槲皮素通过脂肪细胞COX2–PGE2–EP4信号促进脂肪产热并改善代谢稳态",
        "study_design": "冷暴露及高脂饮食小鼠、棕色脂肪细胞和3T3-L1细胞实验，结合蛋白组学、基因敲低、药理抑制及脂肪细胞特异性Cox2敲除。",
        "zh_summary": "槲皮素处理增强小鼠冷耐受、氧耗和脂肪产热，并在高脂饮食模型中减少体重增长和脂肪量、改善糖脂代谢。研究提出脂肪细胞COX2依赖的PGE2–EP4–cAMP–PKA信号促进UCP1相关产热程序；Cox2敲低或EP4抑制削弱相应细胞反应，脂肪细胞特异性Cox2缺失削弱小鼠产热反应。",
        "evidence_boundary": "属于临床前机制证据，不能外推为人体口服槲皮素的减脂效果；高脂饮食条件下COX2的必要性及EP4、PKA的具体作用仍待明确。",
    },
    "42785535": {
        "domain_code": "weight_management", "primary_route": "entry_4_regional_adipose",
        "zh_title": "老鹳草素通过β肾上腺素能受体相关cAMP–LKB1–AMPK信号减轻高脂饮食小鼠内脏脂肪病理性扩张",
        "study_design": "高脂饮食小鼠及3T3-L1脂肪细胞实验，采用micro-CT、组织学、代谢指标检测及普萘洛尔阻断验证。",
        "zh_summary": "老鹳草素在不影响摄食量的情况下减少高脂饮食小鼠体重增长和内脏脂肪扩张，减轻脂肪细胞肥大与炎症；同时抑制SREBP-1/FAS相关脂质生成并增强PGC-1α/ATGL相关脂解。普萘洛尔可逆转其引起的cAMP积累、LKB1–AMPK激活和内脏脂肪代谢重塑。",
        "evidence_boundary": "结果限于小鼠和脂肪细胞，β受体相关信号为机制线索；尚缺乏人体腹型肥胖疗效、安全性和有效剂量证据。",
    },
    "43095832": {
        "domain_code": "weight_management", "primary_route": "entry_4_regional_adipose",
        "zh_title": "GLP-1输注对肥胖女性脂肪组织炎症相关基因表达的影响：随机交叉试验",
        "study_design": "11名肥胖女性参加单盲、随机、交叉试验，分别接受4小时GLP-1或生理盐水输注，输注前后采集皮下脂肪组织活检。",
        "zh_summary": "GLP-1输注使循环GLP-1约升高两倍，下调TNF、C2、CD4和MAPKAPK2等促炎基因，并上调抗炎调节因子TOLLIP；与脂肪组织重塑相关的MAP2K1、MAP2K4、RIPK2和PLA2G4A表达亦增加。研究提示短时生理性GLP-1暴露可影响人体脂肪组织炎症和早期重塑相关转录。",
        "evidence_boundary": "仅11名女性、单次4小时输注，结局为皮下脂肪基因表达；不能据此推断长期减重、临床抗炎获益或对内脏脂肪的作用。",
    },
    "42386282": {
        "domain_code": "musculoskeletal_health", "primary_route": "entry_1_gut_joint_association",
        "zh_title": "膝骨关节炎与髋骨关节炎具有不同的肠道菌群和代谢组特征",
        "study_design": "观察性研究：膝骨关节炎24人、髋骨关节炎24人及按年龄、性别和BMI匹配的无骨关节炎对照12人；粪便16S rRNA测序联合空腹血浆代谢组分析。",
        "zh_summary": "膝、髋骨关节炎呈现共享及关节部位特异的菌群和代谢特征。髋骨关节炎组α多样性低于对照；多变量模型识别出组间差异菌类，差异菌类与多种代谢物相关，涉及精氨酸合成、鞘脂代谢和叶酸一碳代谢等通路。",
        "evidence_boundary": "样本较小且为横断面关联，无法证明菌群变化导致骨关节炎，也不能直接用于诊断或指导个体化干预。",
    },
    "42839869": {
        "domain_code": "musculoskeletal_health", "primary_route": "entry_1_gut_joint_association",
        "zh_title": "中国类风湿关节炎患者肠道菌群与粪便代谢物整合分析：与疾病活动度的关联",
        "study_design": "横断面观察研究，纳入28名类风湿关节炎患者和19名健康对照，进行16S rRNA测序及非靶向粪便代谢组分析。",
        "zh_summary": "患者菌群多样性及组成与健康对照不同，联合OTU和ASV分析识别出8个差异菌属和3个差异菌种。Allisonella在患者中富集并与疾病活动度正相关；青春双歧杆菌与自身抗体／炎症指标呈负相关趋势。代谢组提示不饱和脂肪酸合成和色氨酸代谢异常，部分菌群—代谢物组合与疾病活动度相关。",
        "evidence_boundary": "样本量小且为横断面关联，相关趋势和候选生物标志物均需更大独立队列验证，不能作因果或疗效推断。",
    },
    "42888947": {
        "domain_code": "musculoskeletal_health", "primary_route": "entry_2_microbiome_mechanism",
        "zh_title": "靶向清除肠道活性氧通过菌群代谢物犬尿喹啉酸及AhR通路调节Treg/Th17平衡，缓解类风湿关节炎",
        "study_design": "胶原诱导性关节炎小鼠及初始CD4+T细胞实验，使用黑磷纳米片清除肠道ROS，并补充犬尿喹啉酸验证机制。",
        "zh_summary": "口服黑磷纳米片减轻模型小鼠疾病严重度，改变菌群和代谢谱并提高色氨酸来源代谢物犬尿喹啉酸。机制实验显示该代谢物激活AhR，通过抑制AKT/mTOR促进初始CD4+T细胞向Treg分化；补充犬尿喹啉酸有助于维持Treg/Th17平衡、减轻关节炎并增强肠屏障完整性。",
        "evidence_boundary": "动物和细胞机制证据不能证明纳米材料或代谢物对人体类风湿关节炎的疗效与安全性，人体菌群代谢和剂量关系仍待研究。",
    },
    "43138930": {
        "domain_code": "musculoskeletal_health", "primary_route": "entry_2_microbiome_mechanism",
        "zh_title": "蒙药Garidi Shiwuwei丸活性成分Blestrianol A通过调节肝脏胆汁酸代谢和滑膜炎症缓解类风湿关节炎",
        "study_design": "胶原诱导性关节炎小鼠和体外实验，整合代谢组、转录组、蛋白组、基因沉默、表面等离子共振及细胞热位移验证。",
        "zh_summary": "该复方减轻模型小鼠关节炎、骨侵蚀和关节炎症，并提高循环鹅去氧胆酸水平。研究提出肝脏PPARα–CYP7A1/CYP7B1–鹅去氧胆酸轴抑制滑膜PLSCR1相关炎症；Blestrianol A可直接结合PPARα并复现部分作用。基因沉默及联合用药实验为通路提供了进一步支持。",
        "evidence_boundary": "主要为动物及细胞研究，摘要未证明该胆汁酸变化一定由肠道菌群介导；复方、单体及联合用药的人体疗效和安全性均待验证。",
    },
}

soup = BeautifulSoup(old_html, "html.parser")
old_cards = {}
for article in soup.find_all("article"):
    meta = article.find(class_="meta").get_text(" ", strip=True)
    pmid = meta.split("PMID ", 1)[1].split(" ", 1)[0]
    old_cards[pmid] = {
        "zh_title": article.find("h4").get_text(" ", strip=True),
        "zh_summary": article.find("p").get_text(" ", strip=True),
        "study_design": article.find(class_="meta").get_text(" ", strip=True).split(" · ")[-1],
        "evidence_boundary": "证据边界见中文摘要说明。",
    }

records = {r["pmid"]: r for route in search.values() for r in route["records"] if r["pmid"] in new_content}
assert set(records) == set(new_content)
data["rejected_previous_pmids"].update(removed)
data["items"] = [item for item in data["items"] if item["pmid"] not in removed]
for item in data["items"]:
    item["review_status"] = "retained_candidate"
for pmid, content in new_content.items():
    record = records[pmid]
    item = {
        "domain_code": content["domain_code"],
        "primary_route": content["primary_route"],
        "matched_routes": [route for route, result in search.items() if any(r["pmid"] == pmid for r in result["records"])],
        "candidate_domains": [content["domain_code"]],
        "review_status": "supplemental_candidate",
        "pmid": pmid,
        "doi_url": f"https://doi.org/{record['doi']}" if record["doi"] else None,
        "pubmed_url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
        "record": record,
        "selection_note": "按用户指定入口原检索式补充；仅供候选池审阅，不计入正式10篇配额。",
        "search_window": {"mindate": "2025/12/24", "maxdate": "2026/12/24", "datetype": "pdat", "sort": "pub date"},
    }
    data["items"].append(item)
base = [x for x in data["items"] if x["review_status"] == "retained_candidate"]
supplemental = [x for x in data["items"] if x["review_status"] == "supplemental_candidate"]
data["summary"] = dict(Counter(x["domain_code"] for x in base))
data["supplemental_summary"] = dict(Counter(x["domain_code"] for x in supplemental))
data["total"] = len(data["items"])
data["total_retained"] = len(base)
data["total_supplemental"] = len(supplemental)
data["review_note"] = "补充候选不计入正式配额；用户确认最终入选后再按各入口及领域上限调整。"
data_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

routes = {
    "entry_1_tcm_constitution": "入口一｜中医体质与脾胃调养",
    "entry_2_intake_gut_metabolism": "入口二｜控摄入、胃肠功能与肠道代谢",
    "entry_3_adipose_energy_targets": "入口三｜脂肪代谢、能量消耗与分子靶点",
    "entry_4_regional_adipose": "入口四｜局部脂肪分布的分子靶点与调控机制",
    "entry_1_gut_joint_association": "入口一｜肠道菌群与关节疾病的关联",
    "entry_2_microbiome_mechanism": "入口二｜肠道菌群相关作用机制",
    "entry_3_microbiome_intervention": "入口三｜肠道菌群相关干预",
    "entry_4_bone_remodeling": "入口四｜骨骼代谢与骨重塑机制",
    "entry_3_natural_nutrition": "入口三｜衰老主题 × 中药、天然产物及营养相关研究",
    "entry_4_priority_journals": "入口四｜重点期刊 × 衰老主题",
}
domains = [("healthy_aging", "延衰"), ("weight_management", "体型管理"), ("musculoskeletal_health", "肌骨关节")]

def card(item, content, supplemental=False):
    r = item["record"]
    date = next((d for d in r.get("article_dates", []) if d.get("date_type") == "Electronic"), None)
    online = "-".join(date[k] for k in ("year", "month", "day") if date.get(k)) if date else ""
    pubtype = "随机交叉人体试验" if item["pmid"] == "43095832" else ("人体观察性研究" if item["pmid"] in {"42386282", "42839869"} else ("动物／细胞机制研究" if supplemental else content["study_design"]))
    badge = '<span class="badge">补充候选 · 待您决定是否入选</span>' if supplemental else ""
    design = f'<p><strong>研究设计：</strong>{escape(content["study_design"])}</p>' if supplemental else ""
    boundary = f'<p class="boundary"><strong>证据边界：</strong>{escape(content["evidence_boundary"])}</p>' if supplemental else ""
    return f'''<article class="{'supplemental' if supplemental else ''}">{badge}<div class="meta">PMID {item['pmid']} · {escape(r['journal'] or '')} · {pubtype}{' · 在线发表 ' + online if online else ''}</div>
<h4>{escape(content['zh_title'])}</h4>{design}<p><strong>核心内容：</strong>{escape(content['zh_summary'])}</p>{boundary}
<details><summary>查看英文原始标题</summary><p class="en">{escape(r['title'])}</p></details>
<a href="https://pubmed.ncbi.nlm.nih.gov/{item['pmid']}/" target="_blank" rel="noopener">查看 PubMed 原始摘要 →</a>{' · <a href="https://doi.org/' + escape(r['doi']) + '" target="_blank" rel="noopener">DOI</a>' if r.get('doi') else ''}</article>'''

sections = []
for domain_code, domain_name in domains:
    retained_domain = [x for x in base if x["domain_code"] == domain_code]
    supplemental_domain = [x for x in supplemental if x["domain_code"] == domain_code]
    chunks = [f'<section id="{domain_code}"><div class="section-title"><h2>{domain_name}</h2><strong>保留候选 {len(retained_domain)} 篇' + (f' · 新增补充 {len(supplemental_domain)} 篇' if supplemental_domain else '') + '</strong></div>']
    domain_routes = []
    for item in retained_domain + supplemental_domain:
        if item["primary_route"] not in domain_routes:
            domain_routes.append(item["primary_route"])
    for route in domain_routes:
        route_base = [x for x in retained_domain if x["primary_route"] == route]
        route_new = [x for x in supplemental_domain if x["primary_route"] == route]
        chunks.append(f'<h3>{routes[route]}<span>保留 {len(route_base)} 篇' + (f' · 补充 {len(route_new)} 篇' if route_new else '') + '</span></h3>')
        for item in route_base:
            chunks.append(card(item, old_cards[item["pmid"]]))
        if route_new:
            chunks.append('<div class="pool-label">以下为本次按原检索式新增的补充候选，尚未替换其他保留文献：</div>')
            for item in route_new:
                chunks.append(card(item, new_content[item["pmid"]], True))
    chunks.append('</section>')
    sections.append("".join(chunks))

removed_cards = []
for pmid, reason in removed.items():
    content = old_cards[pmid]
    removed_cards.append(f'<li><strong>{escape(content["zh_title"])}</strong><br><span>PMID {pmid} · {escape(reason)}</span></li>')

html = f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>中文候选文献审阅 · 科研文献速递</title><style>
:root{{--ink:#172c27;--paper:#f4f1e9;--accent:#b84a32;--muted:#68766f}}*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font:16px/1.75 system-ui,"Microsoft YaHei",sans-serif}}main{{max-width:1040px;margin:auto;padding:48px 24px}}header{{border-bottom:3px solid var(--ink);padding-bottom:28px}}h1{{font-size:38px;margin:8px 0}}h2{{font-size:28px;margin:0}}h3{{margin:34px 0 12px;border-left:4px solid var(--accent);padding-left:12px}}h3 span{{float:right;font-size:14px;color:var(--muted)}}.notice{{background:#fff4cf;border:1px solid #d5b967;padding:16px 20px}}.changes{{background:#fff;border:1px solid #d8ddd7;padding:16px 22px;margin:20px 0}}.changes li{{margin:8px 0}}.changes span{{color:var(--muted);font-size:13px}}nav{{display:flex;gap:10px;flex-wrap:wrap;margin:18px 0}}nav a{{background:var(--ink);color:white;padding:5px 14px;text-decoration:none}}.section-title{{display:flex;justify-content:space-between;align-items:center;margin-top:46px}}article{{background:#fff;padding:22px 24px;margin:12px 0;border:1px solid #d8ddd7}}article h4{{font-size:20px;margin:6px 0 12px}}article p{{margin:10px 0}}article.supplemental{{border-left:4px solid #2d7462}}.badge{{display:inline-block;background:#e3f0e9;color:#205e50;padding:1px 9px;font-size:12px}}.pool-label{{padding:10px 14px;background:#e8eee9;color:#345b4d;font-size:14px}}.meta{{color:var(--muted);font-size:13px}}.boundary{{background:#f5f3eb;padding:10px 12px}}details{{margin:12px 0;font-size:13px;color:var(--muted)}}.en{{font-size:13px}}a{{color:#205e50;font-size:14px}}footer{{margin-top:44px;border-top:1px solid #bcc6bf;padding-top:18px;color:var(--muted);font-size:13px}}@media(max-width:650px){{h1{{font-size:30px}}article{{padding:16px}}h3 span{{float:none;display:block}}.section-title{{align-items:flex-start;gap:10px}}}}
</style></head><body><main><header><small>CANDIDATE REVIEW · 2026-12-24 · REVISED</small><h1>中文候选文献审阅</h1><p>保留候选 19 篇 · 新增补充候选 8 篇 · 尚未发布</p></header>
<p class="notice"><strong>仅供筛选确认，尚未发布，也未提交 GitHub。</strong> 新增文献均按指定入口原检索式获取，检索时间窗为2025-12-24至2026-12-24，并逐篇核对PubMed题录及摘要。补充候选不自动进入正式10篇名单，也不替换其他未点名文献。</p>
<div class="changes"><h2>本次删除的 6 篇</h2><ul>{''.join(removed_cards)}</ul></div>
<nav><a href="#healthy_aging">延衰：保留 5 篇</a><a href="#weight_management">体型管理：保留 6＋补充 4</a><a href="#musculoskeletal_health">肌骨关节：保留 8＋补充 4</a></nav>
{''.join(sections)}<footer>中文内容为原始摘要的概要翻译与证据边界提示，不替代英文原文；未将动物或体外结果表述为人体功效。确认入选后再按入口配额和领域总量生成正式中文结构化详情。</footer></main></body></html>'''
(root / "data/previews/review/2026-12-24-candidates/index.html").write_text(html, encoding="utf-8")
print(json.dumps({"retained": data["summary"], "supplemental": data["supplemental_summary"], "total": data["total"], "preview_articles": len(BeautifulSoup(html, "html.parser").find_all("article"))}, ensure_ascii=False, indent=2))
