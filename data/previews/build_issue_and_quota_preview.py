import copy
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

from literature_intelligence.pipeline.static_site import generate_site

root = Path(__file__).resolve().parents[2]
data = json.loads((root / "site/data/site-data.json").read_text(encoding="utf-8"))
candidates = json.loads((root / "data/candidate_runs/2026-12-24_revised_selection.json").read_text(encoding="utf-8"))
new_search = json.loads((root / "data/previews/completion_candidate_search.json").read_text(encoding="utf-8"))
records = {item["pmid"]: item["record"] for item in candidates["items"]}
records.update({r["pmid"]: r for result in new_search.values() for r in result["records"]})
old_review = (root / "data/previews/review/2026-12-24-candidates/index.html").read_text(encoding="utf-8")
zh = {}
for article in re.findall(r"<article.*?</article>", old_review, flags=re.S):
    match = re.search(r"PMID (\d+)", article)
    if not match:
        continue
    title = re.search(r"<h4>(.*?)</h4>", article, flags=re.S)
    summary = re.search(r"<p>(.*?)</p>", article, flags=re.S)
    if title and summary:
        zh[match.group(1)] = (html.unescape(re.sub("<.*?>", "", title.group(1))), html.unescape(re.sub("<.*?>", "", summary.group(1))))
new_content = {
    "43038532": (
        "穴位埋线用于超重或肥胖女性减重的随机假对照试验",
        "132名18—45岁女性随机接受12周6次穴位埋线或假埋线，并随访至24周。12周时组间BMI和体重差异分别为−0.7 kg/m²和−1.8 kg，24周时差异扩大；腰围、臀围、体脂率和食欲评分亦有改善，心代谢及患者报告结局未见组间差异。单中心、特定女性人群、短期随访及针灸师未盲法限制了外推。",
    ),
    "42815267": (
        "发酵黄精多糖通过肠道菌群—GDCA—TGR5轴增强抗肥胖作用",
        "高脂饮食小鼠研究显示，发酵黄精多糖在降低体重、改善血脂及减轻肝脂肪变和结肠损伤方面优于未发酵多糖。研究结合宏基因组、代谢组和分子验证，提出Akkermansia、甘氨脱氧胆酸及TGR5相关通路参与能量消耗调节；动物及机制结果不能直接外推为人体功效。",
    ),
    "43092842": (
        "富含抗性淀粉的香蕉粉剂量依赖性改善肥胖小鼠代谢并调节肠道菌群",
        "高脂饮食小鼠接受含5%、10%或15%抗性淀粉的青香蕉粉干预8周。体重轨迹、空腹血糖、胰岛素、血脂、糖清除及肝脏和脂肪组织学呈剂量相关改善，15%组最接近正常饮食表型；粪便菌群组成亦发生变化。结果限于动物实验，尚不能证明人体减重效果。",
    ),
    "42957108": (
        "红景天苷靶向HSPA5并抑制PERK相关内质网应激，减轻卵巢切除诱导的骨丢失",
        "卵巢切除大鼠及成骨细胞实验结合血浆蛋白组、表面等离子共振、细胞热位移和基因敲低，验证红景天苷与HSPA5的直接结合及其下游机制。高剂量改善骨体积分数和骨形成指标，Hspa5敲低削弱细胞保护及成骨反应；属于临床前研究，不能据此推断人体骨质疏松疗效。",
    ),
}
for pmid, content in new_content.items():
    zh[pmid] = content
formal = {p["identifiers"].get("pmid"): p for p in data["papers"] if p["identifiers"].get("pmid")}
selection = {
    "weight_management": {
        "name": "体型管理", "note": "目标10篇，全部来自此前已经展示过的候选，不再重新检索。入口二原4篇已按您要求删除，因此保持空缺；为优先满足总量10篇且不重新筛选，入口三、四会超过原单入口上限。",
        "groups": [
            ("入口一｜中医体质与脾胃调养", [("41580165", "new")]),
            ("入口三｜脂肪代谢、能量消耗与分子靶点", [("43085701", "existing"), ("42356469", "new"), ("42695398", "new"), ("43205065", "new"), ("42409346", "new")]),
            ("入口四｜局部脂肪分布机制", [("42785535", "existing"), ("43110340", "existing"), ("41742426", "new"), ("41534526", "new")]),
        ],
    },
    "musculoskeletal_health": {
        "name": "肌骨关节", "note": "目标10篇，全部来自此前已经展示过的候选，不再重新检索。保留较早的一般肌肉研究2篇；入口一3篇、入口二2篇、入口三2篇、入口四1篇。入口四比最低配额少1篇，若补足则总量为11篇。",
        "groups": [
            ("既有一般肌肉研究（不属于四个新入口）", [("42830273", "existing"), ("42896625", "existing")]),
            ("入口一｜肠道菌群与关节疾病关联", [("42386282", "existing"), ("41354462", "new"), ("41475979", "new")]),
            ("入口二｜肠道菌群相关作用机制", [("43159981", "existing"), ("42482368", "new")]),
            ("入口三｜肠道菌群相关干预", [("41829888", "new"), ("41581926", "new")]),
            ("入口四｜骨骼代谢与骨重塑机制", [("42448704", "new")]),
        ],
    },
}
for domain in selection.values():
    domain["total"] = sum(len(items) for _, items in domain["groups"])
    assert domain["total"] == 10

preview = copy.deepcopy(data)
preview["publication_status"] = "preview"
preview["generated_at"] = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
out = root / "data/previews/review/2026-12-24-issue-domain-preview"
result = generate_site(preview, out)

def card(pmid, status):
    title = formal[pmid]["ai_title"] if status == "existing" else zh[pmid][0]
    if status == "existing":
        summary = formal[pmid]["report"]["core_results"][0]
        badge = "正式网页已收录"
        css = "existing"
    else:
        summary = zh[pmid][1]
        badge = "拟新增 · 待确认"
        css = "new"
    journal = records[pmid]["journal"] if pmid in records else formal[pmid]["journal"]
    return f'''<article class="{css}"><span class="badge">{badge}</span><div class="meta">PMID {pmid} · {html.escape(journal)}</div><h3>{html.escape(title)}</h3><p>{html.escape(summary)}</p><a href="https://pubmed.ncbi.nlm.nih.gov/{pmid}/" target="_blank" rel="noopener">PubMed原始摘要 →</a></article>'''

sections = []
for domain_code, domain in selection.items():
    groups = []
    for route, items in domain["groups"]:
        groups.append(f'<h2>{html.escape(route)}<span>{len(items)}篇</span></h2>')
        groups.extend(card(pmid, status) for pmid, status in items)
    sections.append(f'<section id="{domain_code}"><div class="domain-head"><h1>{domain["name"]}：拟配置10篇</h1><p>{html.escape(domain["note"])}</p></div>{"".join(groups)}</section>')
selection_html = f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>体型管理与肌骨关节10篇配置预览</title><style>body{{margin:0;background:#f4f1e9;color:#172c27;font:16px/1.75 system-ui,"Microsoft YaHei",sans-serif}}main{{max-width:1040px;margin:auto;padding:42px 24px}}a{{color:#205e50}}.top{{display:flex;justify-content:space-between;gap:18px;align-items:center;border-bottom:3px solid #172c27;padding-bottom:20px}}.notice{{background:#fff4cf;border:1px solid #d5b967;padding:15px 18px}}.domain-head{{margin-top:44px;background:#172c27;color:#fff;padding:20px 24px}}.domain-head h1{{margin:0 0 8px;font-size:30px}}.domain-head p{{margin:0}}h2{{font-size:21px;border-left:4px solid #b84a32;padding-left:12px;margin:32px 0 12px}}h2 span{{float:right;font-size:13px;color:#68766f}}article{{background:#fff;padding:20px 22px;margin:12px 0;border:1px solid #d8ddd7}}article.new{{border-left:4px solid #b84a32}}article.existing{{border-left:4px solid #2d7462}}h3{{font-size:19px;line-height:1.5;margin:6px 0 10px}}.badge{{font-size:12px;background:#e8eee9;color:#205e50;padding:2px 8px}}.new .badge{{background:#fff0df;color:#9b4c24}}.meta{{font-size:13px;color:#68766f}}@media(max-width:650px){{h2 span{{float:none;display:block}}.top{{display:block}}}}</style></head><body><main><div class="top"><div><small>SELECTION PREVIEW · 2026-12-24</small><h1>两个领域各10篇配置预览</h1></div><a href="archive/2026-12-24/">查看期数标签交互预览 →</a></div><p class="notice"><strong>这是名单与页面方案预览，尚未正式发布。</strong> 绿色为已收录，橙色为拟新增。此前只发布了逐篇明确确认的5篇，原候选池未同步发布，是页面篇数不足的主要原因；本次不把未列出的候选自动纳入。</p>{''.join(sections)}</main></body></html>'''
(out / "selection.html").write_text(selection_html, encoding="utf-8")
issue = out / "archive/2026-12-24/index.html"
issue_html = issue.read_text(encoding="utf-8")
notice = '<div style="background:#fff4cf;border:1px solid #d5b967;padding:14px 18px;margin:18px 0"><strong>预览版：</strong>点击下方领域标签查看“本期×领域”筛选页。<a href="../../selection.html">同时查看两个领域各10篇的配置方案 →</a></div>'
issue.write_text(issue_html.replace('<main class="shell">', '<main class="shell">' + notice, 1), encoding="utf-8")
print(json.dumps({"preview": out.as_posix(), "selection_counts": {key: value["total"] for key, value in selection.items()}, "generated_files": len(result["generated_files"])}, ensure_ascii=False, indent=2))
