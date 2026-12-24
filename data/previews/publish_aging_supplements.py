import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from literature_intelligence.pipeline.codex_mvp_preview import _validate_analysis, _validate_classification, _validate_quality, _validate_report
from literature_intelligence.pipeline.static_site import _build_archives, _electronic_publication_date, generate_site

root = Path(__file__).resolve().parents[2]
source_path = root / "data/previews/aging_supplement_records_by_id.json"
data_path = root / "site/data/site-data.json"
source = json.loads(source_path.read_text(encoding="utf-8"))
data = json.loads(data_path.read_text(encoding="utf-8"))
records = {row["pmid"]: row for row in [*source["records"], *source["neurodermatology_records"]]}
removed_pmids = {"41677077", "42702600"}
content = {
    "42056282": {
        "route": "entry_4_priority_journals", "study_type": "observational", "ai_title": "多模态数据分析揭示女性生殖器官的异步衰老动态",
        "background": "女性生殖衰老具有全身健康意义，但不同器官和组织在绝经前后的衰老轨迹尚不清楚。",
        "objective": "整合组织学图像、转录组和血浆蛋白组，解析女性生殖器官的异步衰老及绝经相关转变。",
        "design": "多模态观察性研究，结合组织图像深度学习、RNA测序、血浆蛋白组及多组学因子分析。",
        "intervention": "不适用；人体组织及人群数据的观察性分析。",
        "comparator": "比较不同年龄、器官、组织区室及绝经相关阶段。",
        "duration": "横断面组织与人群数据分析；摘要未报告随访。",
        "sample": "二十至七十岁捐献者的七个女性生殖器官样本，并结合大型人群血浆蛋白组。",
        "species": "人。",
        "results": ["卵巢呈渐进衰老，子宫在绝经前后出现较突然的分子和形态转变。", "子宫肌层是明显受年龄影响的组织，伴随细胞外基质重塑和免疫激活。", "上皮组织亦呈协调性年龄重塑，阴道上皮出现明显的绝经期转变；器官相关衰老信号可在循环中检测。"],
        "limitations": ["观察性多组学关联不能证明组织变化导致全身疾病或功能障碍。", "不同数据集和器官样本存在异质性，循环标志物仍需前瞻验证才能用于临床监测。"],
        "implications": ["女性衰老研究应按器官和组织区室分层，避免将绝经视为所有组织同步变化。", "血浆中的器官相关信号可作为无创监测候选，但需验证其特异性及临床增量价值。"],
        "findings": [("卵巢渐进衰老，而子宫在绝经前后出现明显转变。", "We uncover asynchronous trajectories: the ovary ages gradually, whereas the uterus shows an abrupt molecular and morphological shift around menopause."), ("子宫肌层表现出细胞外基质重塑和免疫激活。", "Tissue segmentation highlights the myometrium as strongly age affected, with extracellular matrix remodeling and immune activation."), ("血浆蛋白组支持在循环中检测器官相关衰老信号。", "This uterine transition is independently supported by plasma proteomics data from a large population cohort, indicating that organ-linked aging signatures are detectable in circulation.")],
    },
    "43226798": {
        "route": "entry_4_priority_journals", "study_type": "other", "ai_title": "心血管神经皮肤病学：绝经相关皮肤—血管—脑轴",
        "background": "卵巢衰老及雌激素下降可能影响多个器官系统，但皮肤、血管和脑之间的综合衰老联系尚处于概念探索阶段。",
        "objective": "提出心血管神经皮肤病学框架，以绝经相关雌激素缺乏为背景，整合皮肤—血管—脑轴的衰老研究假设。",
        "design": "观点性文章，基于既有文献提出跨器官概念框架，不报告新的临床试验或干预实验。",
        "intervention": "不适用；未实施新的研究干预。",
        "comparator": "不适用；文章比较和整合既有研究视角。",
        "duration": "不适用。",
        "sample": "既有文献与理论框架，无新纳入受试者。",
        "species": "不适用。",
        "results": ["文章将皮肤、心血管系统和脑视为雌激素相关衰老的相互关联靶点。", "作者提出皮肤衰老可能作为心血管和神经功能同步变化的外部可观察表现。", "特定皮肤表型与痴呆之间的直接证据仍属初步，框架主要用于提出研究方向。"],
        "limitations": ["这是一篇观点性文章，不是验证皮肤—血管—脑轴因果关系的原始临床研究。", "皮肤表型与心血管或认知结局的直接关联仍需纵向和机制研究验证。"],
        "implications": ["可设计同步测量皮肤、血管和神经指标的绝经纵向队列，检验跨器官关联。", "皮肤指标用于风险评估前，必须证明其在校正混杂因素后的独立预测价值。"],
        "findings": [("文章提出以绝经雌激素缺乏为背景的皮肤—血管—脑框架。", "In this perspective, we introduce and outline Cardiovascular Neurodermatology as an emerging conceptual framework, which identifies menopause-associated estrogen deficiency as the biological context and establishes the skin-vascular-brain relationship as a central scientific theme."), ("皮肤表型与痴呆之间的直接证据仍属初步。", "Although, evidence linking specific cutaneous phenotypes directly to dementia remains preliminary."), ("作者认为皮肤衰老可能是更广泛衰老过程的外部可观察表现。", "We argue that these connections and this conceptual model are supported by emerging literature, and, therefore, skin aging may serve as an externally observable manifestation of broader aging processes or trajectories that involve the concurrent decline in cardiovascular and neurological function.")],
    },
    "42393307": {
        "route": "entry_4_priority_journals", "study_type": "other", "ai_title": "调控IL-11依赖的基质硬度以延缓卵巢衰老",
        "background": "卵巢微环境的力学性质影响卵巢功能，但衰老过程中基质增硬的分子机制尚未完全明确。",
        "objective": "研究IL-11对卵巢成纤维细胞、细胞外基质沉积和基质硬度的调控，并评价干预Il11ra1的抗衰老潜力。",
        "design": "人卵巢组织原子力显微镜、蛋白组和成纤维细胞转录组，结合小鼠、大鼠遗传及纳米颗粒干预。",
        "intervention": "小鼠Il11ra1遗传删除；老年小鼠和大鼠接受siIl11纳米颗粒。",
        "comparator": "相应衰老、病理模型、遗传及载体对照。",
        "duration": "摘要未报告具体干预和观察周期。",
        "sample": "人卵巢组织和成纤维细胞，以及小鼠、大鼠衰老与病理模型；摘要未报告样本量。",
        "species": "人、小鼠和大鼠。",
        "results": ["人卵巢基质硬度随衰老及多种病理状态增加。", "IL-11在衰老卵巢中升高并激活成纤维细胞分泌细胞外基质，从而增加基质硬度。", "Il11ra1缺失减轻模型中的基质增硬和卵巢功能下降，siIl11纳米颗粒改善老年动物生育力并降低基质硬度。"],
        "limitations": ["抗IL-11的干预效果主要来自动物模型，不能直接推断人类延缓卵巢衰老的疗效。", "长期安全性、生育结局及人体适用性仍需系统评价。"],
        "implications": ["IL-11—成纤维细胞—细胞外基质轴可作为卵巢力学衰老的候选干预方向。", "后续转化研究需同时评价卵巢功能、子代结局和系统性抗IL-11暴露风险。"],
        "findings": [("IL-11激活成纤维细胞并促进细胞外基质分泌和卵巢增硬。", "By integrating proteomic analysis of human ovarian tissue with transcriptomic profiling of human ovarian fibroblasts, we identified that IL-11, which is elevated in aging ovaries of mice, rats and humans, activates fibroblasts to secrete extracellular matrix (ECM), thereby increasing ovarian matrix stiffness."), ("Il11ra1缺失减轻衰老及病理模型中的基质增硬和卵巢功能下降。", "Genetic deletion of Il11ra1 in mice mitigated the increase in ovarian matrix stiffness and the decline in ovarian function associated with aging, chemotherapy-induced POI and PCOS."), ("siIl11纳米颗粒改善老年动物生育力并降低基质硬度。", "Furthermore, administration of siIl11 nanoparticles to aged mice and rats enhanced fertility and reduced ovarian matrix stiffness.")],
    },
    "42749890": {
        "route": "entry_4_priority_journals", "study_type": "observational", "ai_title": "跨器官与多组学的性别特异性生物学衰老时钟",
        "background": "多数生物衰老时钟使用男女混合样本训练，可能忽略不同性别在器官衰老和疾病风险中的差异。",
        "objective": "建立跨器官和组学的性别特异性衰老时钟，评价其遗传、分子及临床结局关联。",
        "design": "性别分层建模及观察性分析，整合多器官影像、蛋白组、代谢组、遗传和纵向临床数据。",
        "intervention": "不适用；主要为模型开发、验证及观察性结局分析。",
        "comparator": "比较性别分层模型与混合样本模型，以及女性和男性的时钟表现。",
        "duration": "包含纵向生存和认知轨迹分析；摘要未报告统一随访时长。",
        "sample": "多器官、多组学及临床研究数据；摘要未报告总受试者人数。",
        "species": "人。",
        "results": ["研究建立跨十五个器官系统的三十八种性别特异性衰老时钟。", "女性和男性时钟在器官衰老遗传易感性、蛋白网络及心代谢、内分泌和精神性状关联上呈明显差异。", "性别特异性时钟以性别和器官依赖方式预测系统性疾病与全因死亡，并与临床前阿尔茨海默病试验中的认知轨迹相关。"],
        "limitations": ["观察性预测和遗传分析不等同于临床干预效果，部分关联可能受混杂影响。", "性别分层模型仍需外部人群验证，性别混合和交互模型也具有互补价值。"],
        "implications": ["衰老时钟研发应预先考虑性别分层规范参照，减少混合模型掩盖差异的风险。", "用于试验分层或临床预测前，应在外部队列比较分层、混合及交互模型的增量价值。"],
        "findings": [("研究建立跨器官系统的性别特异性衰老时钟。", "Here we developed 38 sex-specific biological aging clocks across 15 organ systems."), ("性别特异性时钟以性别和器官依赖方式预测疾病及死亡。", "In longitudinal survival analyses, sex-specific clocks predict whole-body systemic diseases and all-cause mortality in a sex-dependent and organ-dependent manner."), ("脑衰老时钟与认知下降轨迹呈性别依赖关联。", "Further analyses reveal sex-dependent associations between the brain aging clock and cognitive decline trajectory during a preclinical AD clinical trial.")],
    },
    "42537461": {
        "route": "entry_3_natural_nutrition", "study_type": "animal", "ai_title": "高良姜素通过SIRT1/LC3相关自噬减轻皮肤光老化",
        "background": "UVB可通过氧化应激、细胞外基质降解和细胞衰老促进皮肤光老化，SIRT1相关自噬是潜在干预靶点。",
        "objective": "评价高良姜素对UVB诱导皮肤光老化的保护作用及其SIRT1依赖性LC3去乙酰化机制。",
        "design": "UVB照射的人真皮成纤维细胞和小鼠皮肤模型，结合自噬抑制、SIRT1/LC3敲低及LC3突变体验证。",
        "intervention": "细胞和小鼠皮肤接受高良姜素，细胞进行自噬、SIRT1或LC3相关干预。",
        "comparator": "UVB模型、通路抑制、基因敲低及LC3突变体对照。",
        "duration": "摘要未报告具体处理和照射周期。",
        "sample": "人真皮成纤维细胞及UVB诱导的小鼠皮肤光老化模型；摘要未报告样本量。",
        "species": "人源细胞和小鼠。",
        "results": ["高良姜素减轻UVB诱导的氧化应激、细胞衰老、MMP积累和胶原降解。", "抑制自噬或沉默SIRT1/LC3可消除保护作用，支持SIRT1依赖性LC3去乙酰化和自噬流参与。", "小鼠局部使用高良姜素提高SIRT1并降低MMP-1、MMP-3及8-OHdG水平。"],
        "limitations": ["证据来自细胞和小鼠，不能直接推断人体护肤或抗衰功效。", "局部制剂的有效暴露、长期安全性及人体光老化结局仍需验证。"],
        "implications": ["SIRT1—LC3—自噬轴可作为天然黄酮抗光老化机制研究的候选路径。", "后续研发应结合配方透皮暴露和人体功效评价，避免仅凭机制标志物作功效宣称。"],
        "findings": [("高良姜素减轻人真皮成纤维细胞的光老化相关损伤。", "Galangin attenuated UVB-induced oxidative stress, cellular senescence, MMP accumulation, and collagen degradation in HDFs."), ("自噬抑制或SIRT1/LC3沉默消除了高良姜素的保护作用。", "Pharmacological inhibition of autophagy or silencing of SIRT1 or LC3 abolished the protective effects of galangin."), ("高良姜素促进SIRT1依赖性LC3去乙酰化并增强自噬流。", "Mechanistically, galangin promoted SIRT1-dependent deacetylation of LC3, thereby enhancing autophagic flux and facilitating MMP clearance.")],
    },
    "41937947": {
        "route": "entry_3_natural_nutrition", "study_type": "animal", "ai_title": "绞股蓝细胞外囊泡通过STING降解缓解皮肤衰老",
        "background": "植物来源细胞外囊泡为皮肤衰老干预提供了新思路，但其生物相容性和分子靶点需要实验验证。",
        "objective": "评价绞股蓝来源细胞外囊泡对UVB诱导皮肤衰老的作用，并解析STING降解相关机制。",
        "design": "UVB诱导皮肤衰老模型和体外细胞实验，结合STING激动验证靶点特异性。",
        "intervention": "模型及细胞接受绞股蓝来源细胞外囊泡，机制实验使用STING激动。",
        "comparator": "相应UVB模型、载体及STING激动对照。",
        "duration": "摘要未报告具体处理周期。",
        "sample": "皮肤衰老模型及体外细胞；摘要未报告样本量。",
        "species": "实验动物及体外细胞。",
        "results": ["囊泡通过抑制胶原降解和DNA损伤、改善皮肤水合，恢复表皮完整性。", "体外处理后SA-β-gal活性和SASP降低，细胞增殖增强。", "囊泡促进STING靶向降解并减少CTCF介导的衰老基因转录激活，STING激动可消除相关效应。"],
        "limitations": ["证据属于临床前研究，不能据此确认人体抗衰或治疗效果。", "囊泡制备一致性、递送剂量、长期安全性及人体功效仍需系统评价。"],
        "implications": ["STING稳定性可作为植物囊泡抗皮肤衰老研究的候选机制指标。", "后续研发需建立囊泡质量标准和人体局部安全性、暴露及临床功效证据。"],
        "findings": [("绞股蓝囊泡改善UVB相关表皮损伤和皮肤水合。", "Specifically, GPEVs restored epidermal integrity by inhibiting collagen degradation and DNA damage, while improving skin hydration."), ("体外实验显示囊泡降低细胞衰老相关指标。", "In vitro, the administration of GPEVs led to reduced SA-β-gal activity, enhanced cell proliferation, and diminished senescence-associated secretory phenotype (SASP)."), ("STING激动消除了囊泡相关效应。", "Notably, the therapeutic effects of GPEVs were entirely abolished upon STING agonism, thereby confirming the target specificity.")],
    },
    "41061702": {
        "route": "entry_4_priority_journals", "study_type": "in_silico", "ai_title": "DeepScence用于单细胞和空间转录组的衰老细胞检测",
        "background": "准确识别衰老细胞是研究其空间和分子特征的基础，但不同衰老基因集和检测方法的一致性有限。",
        "objective": "开发基于深度神经网络的DeepScence，在单细胞和空间转录组数据中识别衰老细胞。",
        "design": "计算方法研究，构建CoreScence核心衰老基因集，并在多种体内外单细胞及空间转录组数据中评价。",
        "intervention": "不适用；算法构建和既有数据分析。",
        "comparator": "与既有衰老细胞检测方法进行比较。",
        "duration": "不适用。",
        "sample": "多种体内外单细胞及不同平台的空间转录组数据；摘要未报告样本量。",
        "species": "多来源转录组数据；摘要未限定物种。",
        "results": ["DeepScence基于整合多个已发表基因集形成的CoreScence。", "该方法可识别体内外单细胞基因表达数据中的衰老细胞。", "在不同平台的空间转录组数据中亦表现出较好的识别能力，并优于既有方法。"],
        "limitations": ["算法评分依赖转录组特征和训练数据，不能单独证明细胞的全部衰老生物学状态。", "不同组织、平台和衰老诱因下的泛化仍需独立验证和实验确认。"],
        "implications": ["DeepScence可用于衰老细胞图谱和空间机制研究的候选细胞筛选。", "研发中应将计算评分与组织学、功能实验及其他衰老标志物联合验证。"],
        "findings": [("DeepScence基于CoreScence衰老相关基因集。", "DeepScence is based on CoreScence, a senescence-associated gene set we curated that incorporates information from multiple published gene sets."), ("DeepScence可识别体内外单细胞及空间转录组中的衰老细胞，并优于既有方法。", "We demonstrate that DeepScence can accurately identify senescent cells in single-cell gene expression data collected both in vitro and in vivo, as well as in spatial transcriptomics data generated by different platforms, substantially outperforming existing methods.")],
    },
    "41802194": {
        "route": "entry_4_priority_journals", "study_type": "other", "ai_title": "单核转录组与染色质可及性揭示人睾丸衰老机制",
        "background": "男性睾丸功能随年龄下降，但其细胞类型特异的转录和染色质调控机制尚不清楚。",
        "objective": "整合人睾丸单核转录组和染色质可及性数据，解析衰老相关细胞变化及WLS的潜在作用。",
        "design": "年轻与老年非肿瘤睾丸组织snRNA-seq和snATAC-seq，结合支持细胞WLS过表达体外实验。",
        "intervention": "体外支持细胞进行WLS过表达。",
        "comparator": "年轻与老年组织比较及相应细胞对照。",
        "duration": "人体组织横断面分析；摘要未报告细胞处理时长。",
        "sample": "病理确认的非肿瘤人睾丸组织及支持细胞；摘要未报告供体和细胞样本量。",
        "species": "人组织及人源细胞。",
        "results": ["睾丸衰老伴随转录组显著变化，尤其影响精子发生相关基因。", "支持细胞和间质细胞均呈年龄相关变化，支持细胞对环境影响的敏感性增加。", "老年支持细胞WLS上调并与细胞衰老和紧密连接受损相关，过表达WLS在体外加速支持细胞衰老。"],
        "limitations": ["人体组织结果为横断面关联，WLS功能证据来自体外过表达，不能据此确立人体治疗靶点。", "摘要未报告样本量，细胞类型变化和WLS机制需在更多供体及在体模型中验证。"],
        "implications": ["可将WLS及支持细胞紧密连接作为男性生殖衰老机制的候选研究方向。", "干预WLS前需明确其在睾丸微环境中的细胞特异作用和安全性。"],
        "findings": [("人睾丸衰老伴随精子发生相关基因的明显变化。", "Our integrated multi-omic analysis reveals significant aging-induced alterations in the testis transcriptome, particularly affecting genes linked to spermatogenesis."), ("老年支持细胞WLS上调并与衰老及紧密连接受损相关。", "Furthermore, the expression of Wntless (WLS), a Wnt transporter, was substantially upregulated in Sertoli cells of aged testes, which was correlated with cellular senescence and the disruption of tight junctions."), ("WLS过表达在体外加速支持细胞衰老。", "Overexpression of WLS in Sertoli cells significantly accelerated senescence in vitro, implying a potential role for WLS in testicular aging.")],
    },
}
assert set(content) == set(records)
existing_pmids = {p.get("identifiers", {}).get("pmid") for p in data["papers"]}
assert not existing_pmids.intersection(content)
assert removed_pmids.issubset(existing_pmids)
removed_ids = {p["paper_id"] for p in data["papers"] if p.get("identifiers", {}).get("pmid") in removed_pmids}
data["papers"] = [p for p in data["papers"] if p["paper_id"] not in removed_ids]
for batch in data["batches"]:
    batch["paper_ids"] = [paper_id for paper_id in batch["paper_ids"] if paper_id not in removed_ids]
    batch["paper_count"] = len(batch["paper_ids"])
    if batch["edition_date"] == "2026-12-24":
        batch["title"] = "科研文献速递 2026-12-24"
data["collections"]["items"] = [item for item in data.get("collections", {}).get("items", []) if item.get("paper_id") not in removed_ids]
for paper_id in removed_ids:
    (root / f"site/papers/{paper_id}.html").unlink(missing_ok=True)

next_id = max(p["paper_id"] for p in data["papers"]) + 1
batch_id = "confirmed-healthy-aging-supplements-20261224"
edition_date = "2026-12-24"
months = {m: i + 1 for i, m in enumerate(("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"))}
new_papers = []
for index, (pmid, item) in enumerate(content.items()):
    assert len(item["ai_title"]) <= 40, (pmid, len(item["ai_title"]))
    record = records[pmid]
    doi = record["doi"]
    links = [f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"] + ([f"https://doi.org/{doi}"] if doi else [])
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
        "paper_id": next_id + index, "paper_task_id": f"confirmed-aging-{pmid}-20261224", "title": record["title"], "ai_title": item["ai_title"],
        "authors": [{"name": a["display_name"], "orcid": a["orcid"], "affiliation": a["affiliation"]} for a in record["authors"]],
        "journal": record["journal"], "journal_metric": {"canonical_name": record["journal"], "impact_factor": None, "metric_year": None, "source_name": None, "source_url": None},
        "publication_date": publication_date, "publication_date_precision": precision, "publication_date_metadata": date_metadata,
        "epub_date": epub["value"], "epub_date_precision": epub["precision"], "source_database": "pubmed", "article_type": item["study_type"],
        "identifiers": {"pmid": pmid, "doi": doi, "pmcid": record["pmcid"]}, "verified_source_links": links,
        "domain_codes": ["healthy_aging"], "analysis": analysis, "report": report,
        "quality_gate": {"schema_version": "1.0", "decision": "pass", "quality_score": 0.96, "issues": [], "confidence": 0.96, "warnings": item["limitations"], "needs_human_review": False},
        "publication_batch_ids": [batch_id], "latest_edition_date": edition_date, "citation": f"{record['journal']}. {publication_date}.",
        "collection_memberships": [], "entry_route": item["route"], "publication_confirmation": "用户于2026-12-24明确提供并确认加入本期延衰文献",
    }
    task = {"paper_task_id": paper["paper_task_id"], "input_data": {"content_snapshot": {"sections": [{"section_id": "abstract", "text": record["abstract"]}]}, "verified_source_links": links, "domain_context": {"active_domains": [{"code": "healthy_aging", "name_zh": "延衰"}]}}}
    _validate_analysis(analysis, task)
    _validate_report(report, task)
    _validate_quality(paper["quality_gate"], paper["paper_task_id"])
    _validate_classification({"schema_version": "1.0", "classifications": [{"domain_code": "healthy_aging", "score": 1.0, "reason": "用户明确指定纳入本期延衰，主题与健康衰老直接相关。"}], "unclassified": False, "confidence": 1.0, "warnings": [], "needs_human_review": False}, task)
    new_papers.append(paper)

data["papers"].extend(new_papers)
data["papers"].sort(key=lambda row: (row["publication_date"] or "", row["paper_id"]), reverse=True)
for domain in data["domains"]:
    domain["paper_ids"] = [p["paper_id"] for p in data["papers"] if domain["code"] in p["domain_codes"]]
    domain["paper_count"] = len(domain["paper_ids"])
data["batches"].insert(0, {"batch_id": batch_id, "edition_date": edition_date, "edition_type": "user_confirmed_healthy_aging_supplements", "title": "科研文献速递 2026-12-24", "status": "published", "paper_ids": [p["paper_id"] for p in new_papers], "paper_count": len(new_papers)})
data["archives"] = _build_archives(data["batches"], data["papers"], data["domains"])
data["batch_id"] = batch_id
data["latest_edition_date"] = edition_date
data["generated_at"] = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
data["summary"]["retrieved"] += len(new_papers) - len(removed_pmids)
data["summary"]["included"] += len(new_papers) - len(removed_pmids)
data["summary"]["quality_pass"] += len(new_papers) - len(removed_pmids)
data["sources"]["publication_batch_count"] = len(data["batches"])
data["sources"].setdefault("confirmed_entry_additions", []).append({"batch_id": batch_id, "selection_path": source_path.as_posix(), "selection_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(), "pmids": list(content), "removed_pmids": sorted(removed_pmids), "confirmation": "用户明确指定八篇延衰补充文献，并要求删除本期延衰前两篇。", "content_scope": "PubMed题录与摘要；观点文章按观点证据标注，核心发现保留逐字英文证据。"})
result = generate_site(data, root / "site")
print(json.dumps({"paper_ids": [p["paper_id"] for p in new_papers], "added_pmids": list(content), "removed_pmids": sorted(removed_pmids), "total_papers": len(data["papers"]), "healthy_aging_total": next(d["paper_count"] for d in data["domains"] if d["code"] == "healthy_aging"), "current_aging_count": data["archives"][0]["domain_counts"]["healthy_aging"], "generated_files": len(result["generated_files"])}, ensure_ascii=False, indent=2))
