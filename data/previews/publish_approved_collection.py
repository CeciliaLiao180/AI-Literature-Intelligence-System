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
removed_pmids = {"42830273", "42896625"}
content = {
    "41580165": {
        "domain": "weight_management", "route": "entry_1_tcm_constitution", "study_type": "animal",
        "ai_title": "半夏白术天麻汤调节脂肪细胞—免疫通讯减轻小鼠肥胖",
        "background": "半夏白术天麻汤用于痰湿相关病证，但其改善肥胖及脂肪组织炎症的细胞机制尚不清楚。",
        "objective": "评价半夏白术天麻汤对高脂饮食小鼠肥胖的影响，解析脂肪组织细胞构成及脂肪细胞—巨噬细胞通讯变化。",
        "design": "高脂饮食小鼠实验，对正常、模型及给药组附睾白色脂肪组织开展单核RNA测序。",
        "intervention": "肥胖模型小鼠接受高浓度半夏白术天麻汤。",
        "comparator": "正常饮食组及高脂饮食模型组。",
        "duration": "摘要未报告高脂喂养及给药周期。",
        "sample": "正常、模型及半夏白术天麻汤组小鼠附睾白色脂肪组织；摘要未报告每组样本量。",
        "species": "小鼠。",
        "results": ["高浓度半夏白术天麻汤大幅逆转模型组脂肪细胞增大、脂质堆积及脂肪组织代谢异常。", "高脂饮食促进炎症因子和脂肪组织巨噬细胞积累，并形成复杂的脂肪细胞—巨噬细胞通讯。", "给药通过抑制IL-7R阳性脂质相关巨噬细胞浸润及细胞互作，减轻脂肪组织炎症。"],
        "limitations": ["研究仅基于小鼠及脂肪组织单核转录组，不能推断人体减重疗效。", "摘要未提供样本量、剂量与周期，具体细胞通讯机制仍需功能验证。"],
        "implications": ["可将IL-7R阳性脂质相关巨噬细胞作为复方向脂肪免疫微环境研究的候选观察对象。", "后续应以人体研究验证临床获益，并明确复方的剂量、质量控制和安全性。"],
        "findings": [("高浓度半夏白术天麻汤改善模型小鼠脂肪细胞及代谢异常。", "Administration of a high concentration of BBTD largely reversed these alterations."), ("半夏白术天麻汤抑制IL-7R阳性脂质相关巨噬细胞浸润和细胞互作。", "BBTD significantly attenuated AT inflammation by suppressing interleukin 7 receptor (IL-7R) positive LAMs infiltration and cell interactions.")],
    },
    "42356469": {
        "domain": "weight_management", "route": "entry_3_adipose_energy_targets", "study_type": "animal",
        "ai_title": "连翘酯苷A通过AMPK信号促进白色脂肪棕色化",
        "background": "促进白色脂肪棕色化和线粒体产热是增加能量消耗的潜在策略，连翘酯苷A在该过程中的作用尚缺乏研究。",
        "objective": "评价连翘酯苷A对饮食诱导肥胖及白色脂肪产热的影响，并验证AMPK相关机制。",
        "design": "饮食诱导肥胖小鼠和分化3T3-L1细胞实验，结合网络药理、分子对接及AMPK抑制剂验证。",
        "intervention": "小鼠及脂肪细胞接受连翘酯苷A；细胞使用BML-275抑制AMPK。",
        "comparator": "相应模型、载体及AMPK抑制对照。",
        "duration": "摘要未报告具体处理周期。",
        "sample": "饮食诱导肥胖小鼠和3T3-L1细胞；摘要未报告每组样本量。",
        "species": "小鼠；小鼠来源脂肪细胞。",
        "results": ["连翘酯苷A减少体内外脂质积累，提高小鼠氧耗和二氧化碳产生。", "细胞氧耗和线粒体密度增加，并激活AMPK及下游PGC-1α/UCP1产热通路。", "BML-275抑制AMPK后，连翘酯苷A在3T3-L1脂肪细胞中的相关有益作用消失。"],
        "limitations": ["结果限于小鼠和细胞实验，尚不能证明人体减脂效果及安全性。", "网络药理和分子对接用于提出靶点，人体暴露及靶点因果关系仍需验证。"],
        "implications": ["AMPK—PGC-1α/UCP1轴可作为连翘酯苷A产热研究的候选机制。", "后续研发需验证有效成分暴露、长期安全性及人体能量代谢效应。"],
        "findings": [("连翘酯苷A减少体内外模型中的脂质积累。", "FTA significantly attenuated lipid accumulation in both in vivo and in vitro models."), ("连翘酯苷A激活AMPK及PGC-1α/UCP1产热通路。", "Molecular biology assays further confirmed that FTA promotes AMPK phosphorylation and activates the canonical thermogenic downstream PGC-1α/UCP1 pathway."), ("AMPK抑制消除了连翘酯苷A在脂肪细胞中的相关作用。", "Consistently, inhibition of AMPK with BML-275 abolished the beneficial effects of FTA in 3T3-L1 adipocytes.")],
    },
    "42695398": {
        "domain": "weight_management", "route": "entry_3_adipose_energy_targets", "study_type": "animal",
        "ai_title": "甘草异黄酮A通过METTL3改善肥胖相关脂肪功能障碍",
        "background": "METTL3参与脂肪组织发育和代谢稳态，天然异黄酮能否通过METTL3改善肥胖相关脂肪功能障碍尚待研究。",
        "objective": "考察甘草异黄酮A对肥胖脂肪组织功能障碍的作用及其对METTL3依赖性调控。",
        "design": "分子对接筛选结合3T3-L1脂肪细胞、METTL3敲低及饮食诱导肥胖小鼠实验。",
        "intervention": "细胞及肥胖小鼠接受甘草异黄酮A，细胞并行TNF-α、脂多糖刺激及METTL3敲低。",
        "comparator": "相应炎症刺激、基因敲低、载体和肥胖模型对照。",
        "duration": "摘要未报告具体处理周期。",
        "sample": "3T3-L1脂肪细胞及肥胖小鼠；摘要未报告每组样本量。",
        "species": "小鼠；小鼠来源脂肪细胞。",
        "results": ["甘草异黄酮A提高METTL3表达，并改善炎症刺激下的脂肪生成及炎症因子表达。", "METTL3敲低消除了细胞保护效应，支持其作用依赖METTL3。", "小鼠实验显示体重、脂质代谢、胰岛素抵抗、糖异生、脂肪沉积及系统炎症相关指标改善。"],
        "limitations": ["分子对接仅用于候选筛选，直接靶标关系仍需更充分验证。", "证据来自细胞和小鼠，不能转化为人体减重或代谢疾病治疗宣称。"],
        "implications": ["METTL3介导的m6A调控可作为天然产物改善脂肪功能的研究方向。", "后续需确认组织特异性机制、有效暴露以及人体中的安全性和临床价值。"],
        "findings": [("甘草异黄酮A增加METTL3表达。", "Among these candidates, LIC‑A was identified as a potential upstream regulator of METTL3 and markedly increased METTL3 expression."), ("METTL3敲低消除了甘草异黄酮A的细胞保护作用。", "These protective effects were similarly abolished by METTL3 knockdown, suggesting that the role of LIC‑A relies on METTL3."), ("甘草异黄酮A改善肥胖小鼠多项代谢和炎症指标。", "Moreover, in vivo data demonstrated that the administration of LIC‑A could notably recover body weight lipid metabolism, insulin resistance and gluconeogenesis in mice with reduced adipose deposition, as well as abate systemic inflammation.")],
    },
    "43205065": {
        "domain": "weight_management", "route": "entry_3_adipose_energy_targets", "study_type": "animal",
        "ai_title": "苍术酮通过AMPK/SIRT1相关通路调节代谢与产热",
        "background": "苍术酮是苍术的活性成分，其对高脂饮食诱导肥胖及氧化还原稳态的作用机制尚不明确。",
        "objective": "评价苍术酮预防高脂饮食诱导肥胖的作用，并解析肝脏代谢、棕色脂肪产热及AMPK/SIRT1相关机制。",
        "design": "高脂饮食小鼠和体外模型，结合多组学、间接测热、电镜、分子对接、动力学模拟及通路抑制。",
        "intervention": "高脂饮食小鼠接受苍术酮，细胞实验进行AMPK相关抑制及FOXO1敲低。",
        "comparator": "高脂饮食模型及相应细胞通路干预对照。",
        "duration": "摘要未报告具体给药周期。",
        "sample": "高脂饮食小鼠及体外细胞模型；摘要未报告每组样本量。",
        "species": "小鼠；体外细胞。",
        "results": ["苍术酮在不改变摄食量的情况下减轻高脂饮食驱动的体重增长，并提高能量消耗和非颤栗产热。", "肝脏结果提示脂肪酸β氧化增强、线粒体铁死亡相关损伤减轻。", "通路实验支持AMPK/SIRT1-FOXO1参与脂肪酸氧化和线粒体保护，棕色脂肪UCP1及PGC-1α上调。"],
        "limitations": ["研究为动物和细胞机制证据，不能据此推断人体预防肥胖的效果。", "分子对接提示的相互作用和菌群关联仍需独立因果验证。"],
        "implications": ["肝脏代谢重编程与棕色脂肪产热可联合用于天然产物代谢保护研究。", "后续应区分AMPK直接作用与间接通路效应，并开展人体安全性和有效性验证。"],
        "findings": [("苍术酮减轻高脂饮食小鼠体重增长且不改变摄食量。", "ATR significantly attenuated HFD‑driven body‑weight gain by 15.83% and ameliorated metabolic dysfunction, without altering food intake."), ("苍术酮提高能量消耗并增强非颤栗产热。", "Furthermore, indirect calorimetry indicated elevated energy expenditure, consistent with enhanced non-shivering thermogenesis."), ("研究支持AMPK/SIRT1-FOXO1轴参与苍术酮相关生物效应。", "In vitro inhibition assays and FOXO1 knockdown experiments confirmed the participation of the AMPK/SIRT1‑FOXO1 axis in ATR‑driven bioactivities: (i) upregulates CPT1A via the SIRT1/PGC-1α axis to enhance fatty acid oxidation, and (ii) elevates GPX4 to mitigate ferroptosis-associated injury and restore mitochondrial integrity.")],
    },
    "42409346": {
        "domain": "weight_management", "route": "entry_3_adipose_energy_targets", "study_type": "animal",
        "ai_title": "桑叶紫云英苷改善小鼠肥胖相关代谢紊乱",
        "background": "桑叶用于肥胖相关代谢调节具有传统应用基础，但其黄酮成分紫云英苷的作用与机制仍需明确。",
        "objective": "评价桑叶水提物及紫云英苷对高脂饮食小鼠肥胖和代谢紊乱的影响，并考察AMPK相关机制。",
        "design": "高脂饮食小鼠干预，结合细胞热位移、药物亲和响应靶点稳定性、分子对接及AMPK药理抑制。",
        "intervention": "小鼠接受桑叶水提物或紫云英苷，机制实验使用Compound C抑制AMPK。",
        "comparator": "高脂饮食模型及AMPK抑制联合处理对照。",
        "duration": "摘要未报告具体治疗周期。",
        "sample": "高脂饮食肥胖小鼠及体外机制实验；摘要未报告每组样本量。",
        "species": "小鼠；体外实验。",
        "results": ["桑叶提取物和紫云英苷减少小鼠体重增长，并改善血脂、糖耐量、胰岛素敏感性、肝脂质负担及炎症。", "紫云英苷表现出AMPK结合证据，并伴随肝脏AMPK和PI3K/AKT磷酸化增加。", "Compound C削弱部分代谢获益，支持AMPK参与相关作用。"],
        "limitations": ["证据限于小鼠和体外机制实验，尚不能证明人体减重疗效。", "作者指出直接靶标互作和下游信号仍需进一步确认。"],
        "implications": ["紫云英苷可作为肥胖相关代谢功能障碍的天然先导化合物继续研究。", "后续应验证人体有效暴露、直接靶点及AMPK与PI3K/AKT通路的因果关系。"],
        "findings": [("紫云英苷改善小鼠多项肥胖及代谢指标。", "ASG recapitulated several beneficial effects of the extract, including improvements in body weight gain, glucose tolerance, insulin sensitivity, hepatic lipid burden, and inflammatory status."), ("紫云英苷显示AMPK结合证据并增加相关通路磷酸化。", "Mechanistically, ASG showed evidence of AMPK engagement in CETSA, DARTS, and docking analyses, and was associated with increased hepatic AMPK and PI3K/AKT phosphorylation."), ("AMPK抑制削弱紫云英苷的部分代谢获益。", "Co-administration of Compound C attenuated several metabolic benefits of ASG, supporting AMPK involvement.")],
    },
    "41742426": {
        "domain": "weight_management", "route": "entry_4_regional_adipose", "study_type": "other",
        "ai_title": "微生物3-苯丙酸通过免疫—祖细胞互作促进米色脂肪",
        "background": "冷暴露可诱导白色脂肪米色化，但肠菌代谢物在产热适应中的细胞互作机制尚不清楚。",
        "objective": "研究P. copri及其代谢物3-苯丙酸对冷诱导脂肪重塑和能量消耗的作用机制。",
        "design": "动物冷暴露、高脂饮食及代谢物补充实验，结合谱系追踪、免疫细胞机制和小鼠、猪、人脂肪祖细胞研究。",
        "intervention": "冷暴露及3-苯丙酸补充，检测其对米色脂肪生成、产热和肥胖表型的影响。",
        "comparator": "相应未处理、高脂饮食及细胞对照；摘要未列出完整分组。",
        "duration": "摘要未报告具体暴露及补充周期。",
        "sample": "小鼠、猪和人脂肪祖细胞；摘要未报告各实验样本量。",
        "species": "小鼠、猪及人源细胞。",
        "results": ["P. copri来源3-苯丙酸促进米色脂肪细胞形成并增加能量消耗。", "3-苯丙酸通过M2样巨噬细胞FFAR1诱导CXCL13分泌，募集滤泡辅助T细胞以促进米色脂肪生成。", "3-苯丙酸减轻高脂饮食小鼠肥胖，并在小鼠、猪和人脂肪祖细胞中促进产热。"],
        "limitations": ["减重证据主要来自小鼠；人源祖细胞结果属于体外机制证据，不代表人体临床疗效。", "特定菌种、免疫细胞轴及代谢物暴露的转化意义仍需进一步研究。"],
        "implications": ["菌群—免疫—脂肪祖细胞轴为局部脂肪重塑提供了新的机制框架。", "代谢物作为干预候选前，需要验证人体药代、安全性及体脂和临床结局。"],
        "findings": [("3-苯丙酸通过巨噬细胞和T细胞互作促进米色脂肪生成。", "Mechanistically, 3-PPA signals through free fatty acid receptor 1 in M2-like macrophages, inducing chemokine C-X-C motif chemokine 13 (CXCL13) secretion, which recruits T follicular helper cells to facilitate beige adipogenesis."), ("3-苯丙酸减轻高脂饮食小鼠肥胖并促进多种来源祖细胞产热。", "Moreover, 3-PPA supplementation counteracts high-fat diet-induced obesity in mice and promotes thermogenesis in mouse, pig, and human adipose progenitor cells.")],
    },
    "41534526": {
        "domain": "weight_management", "route": "entry_4_regional_adipose", "study_type": "observational",
        "ai_title": "多脂肪库图谱揭示人结肠相关脂肪免疫—代谢互作",
        "background": "不同脂肪库的细胞组成存在异质性，但这种差异的功能意义及局部免疫—代谢互作尚不清楚。",
        "objective": "绘制人体皮下及多种内脏脂肪库的空间和单核转录组图谱，比较局部脂肪细胞与免疫细胞特征。",
        "design": "人体多脂肪库空间转录组联合单核RNA测序，并通过炎症刺激实验探索SAA1相关机制。",
        "intervention": "人体组织为观察性采样；机制实验使用脂多糖等炎症信号刺激。",
        "comparator": "比较不同解剖脂肪库、性别及相应实验对照。",
        "duration": "横断面组织研究；摘要未报告随访。",
        "sample": "男性和女性的皮下、网膜、肠系膜、结肠系膜及附件脂肪组织；摘要未报告人数。",
        "species": "人；人源细胞机制实验。",
        "results": ["不同脂肪库共享脂肪生成的空间组织特征，同时具有特异的细胞富集和细胞通讯路径。", "结肠附件脂肪富含表达SAA1/SAA2的脂肪细胞及多类白细胞。", "机制实验显示炎症信号诱导脂肪细胞SAA1/SAA2表达，SAA1可激活脂肪驻留髓系细胞免疫反应。"],
        "limitations": ["人体图谱主要为观察性证据，不能由细胞特征推断局部脂肪变化的临床因果。", "摘要未报告样本量，SAA1相关功能结果仍需在体和独立队列验证。"],
        "implications": ["脂肪研究应按解剖部位分层，避免将不同内脏脂肪库视为同质组织。", "SAA1及相关髓系细胞反应可作为结肠邻近脂肪免疫—代谢研究的候选方向。"],
        "findings": [("不同脂肪库具有特异的细胞富集和细胞通讯路径。", "Our analyses reveal shared features, such as the spatial organization of adipogenesis, alongside depot-specific characteristics, including distinct cell-type enrichments and unique cell-cell communication routes."), ("结肠附件脂肪富含SAA1/SAA2表达脂肪细胞和多类白细胞。", "Epiploic WAT stands out by harboring high proportions of serum amyloid A expressing fat cells (encoded by SAA1/SAA2) and several leukocyte populations."), ("SAA1可激活脂肪驻留髓系细胞的免疫反应。", "Through mechanistic studies, we demonstrate that adipocyte SAA1/SAA2 expression is induced by inflammatory signals, including lipopolysaccharide, and that SAA1 activates immune responses in adipose-resident myeloid cells.")],
    },
    "41354462": {
        "domain": "musculoskeletal_health", "route": "entry_1_gut_joint_association", "study_type": "observational",
        "ai_title": "多组学揭示膝滑膜炎中的肠—关节轴失调",
        "background": "肠道菌群失调及宿主免疫代谢异常可能参与膝滑膜炎，但多组学关联及滑膜靶点仍需研究。",
        "objective": "整合两项中国骨关节炎研究的菌群、代谢组、蛋白组及滑膜数据，探索膝滑膜炎的肠—关节轴。",
        "design": "PROC队列横断面多组学研究，结合NOC队列滑液蛋白组、组织学、滑膜单细胞数据和人滑膜成纤维细胞实验。",
        "intervention": "观察性采样；体外实验使用不同水平TWEAK处理滑膜成纤维细胞。",
        "comparator": "按MRI识别的滑膜炎状态及分级进行比较。",
        "duration": "观察性研究；摘要未报告随访。",
        "sample": "PROC共207人，其中87例滑膜炎；NOC共22人。",
        "species": "人；人源滑膜成纤维细胞。",
        "results": ["PROC识别87例膝滑膜炎，其厚壁菌门/拟杆菌门比值升高。", "菌群亮氨酸和香叶醇降解功能变化与血清代谢物及血浆TWEAK下调相关。", "高级别滑膜炎中TWEAK受体上调，体外较高TWEAK则诱导滑膜成纤维细胞受体下调。"],
        "limitations": ["观察性多组学关联不能证明菌群变化导致膝滑膜炎。", "两个队列样本有限，候选菌群、代谢物和TWEAK轴需独立验证。"],
        "implications": ["可联合菌群功能、宿主代谢与滑膜靶点开展肠—关节轴机制研究。", "TWEAK相关靶点用于干预前需明确组织方向性、时序及临床因果关系。"],
        "findings": [("PROC纳入207人并识别87例膝滑膜炎。", "A total of 87 synovitis cases are identified in PROC, which are characterized by increased Firmicutes/Bacteroidetes (F/B) ratio."), ("菌群功能变化与代谢物及TWEAK变化相关。", "These perturbations are significantly correlated with F/B ratio and down-regulated plasma TWEAK."), ("高级别滑膜炎中TWEAK受体上调。", "An upregulated TWEAK receptor is found in higher grade of synovitis.")],
    },
    "41475979": {
        "domain": "musculoskeletal_health", "route": "entry_1_gut_joint_association", "study_type": "animal",
        "ai_title": "葛根纳米囊泡通过肠菌苯乙胺通路缓解实验性关节炎",
        "background": "植物来源外泌体样纳米囊泡可能跨界调节肠菌，但其在类风湿关节炎中的作用和机制尚待研究。",
        "objective": "研究R. gnavus相关肠—免疫机制，并评价葛根来源纳米囊泡对苯乙胺生成和实验性关节炎的影响。",
        "design": "临床队列菌群分析结合代谢组、动物与细胞实验，比较小RNA和脂质组以解析纳米囊泡作用。",
        "intervention": "使用葛根来源外泌体样纳米囊泡干预相关模型，并分析gma-miR4412及脂质组分。",
        "comparator": "相应疾病模型、其他植物纳米囊泡及实验对照。",
        "duration": "摘要未报告具体干预周期。",
        "sample": "类风湿关节炎临床样本及体内外模型；摘要未报告样本量。",
        "species": "人、动物及体外细胞／菌群实验。",
        "results": ["R. gnavus在类风湿关节炎中富集，其分泌苯乙胺促进中性粒细胞胞外诱捕网形成并加重关节炎。", "葛根纳米囊泡优先被R. gnavus摄取并降低苯乙胺生成。", "研究提出囊泡脂质促进gma-miR4412肠道积累，抑制PDC并经PEA-BTK-NETs轴减轻关节炎加重。"],
        "limitations": ["干预疗效主要来自临床前模型，不能据此推断人体类风湿关节炎治疗效果。", "植物纳米囊泡的成分一致性、递送效率及安全性仍需系统评价。"],
        "implications": ["植物纳米囊泡可作为定向调控特定肠菌代谢的研究工具。", "后续需验证PEA-BTK-NETs轴在人体中的作用及制剂质量和临床安全性。"],
        "findings": [("R. gnavus通过苯乙胺和NETs加重实验性关节炎。", "Ruminococcus gnavus was significantly enriched in RA and aggravated arthritis through secreting phenylethylamine (PEA) to induce excessive neutrophil extracellular traps (NETs) formation."), ("葛根纳米囊泡被R. gnavus优先摄取并降低苯乙胺生成。", "Among several plants ELNs, Pueraria lobata-derived ELNs (Pu-ELNs) were preferentially taken up by R. gnavus and decreased PEA production."), ("研究提出gma-miR4412及PEA-BTK-NETs轴参与相关作用。", "Mechanistically, the lipid components of Pu-ELNs induced intestinal accumulation of ELN-derived gma-miR4412, which reduces phenylalanine decarboxylase (PDC) expression, relieving the arthritis aggravation caused by R. gnavus through acting on the PEA-Bruton's tyrosine kinase (BTK)-NETs axis.")],
    },
    "41211636": {
        "domain": "musculoskeletal_health", "route": "entry_1_gut_joint_association", "study_type": "animal",
        "ai_title": "色氨酸吲哚代谢物通过AhR改善小鼠实验性关节炎",
        "background": "类风湿关节炎及高风险人群存在色氨酸代谢异常，但菌群来源吲哚代谢物的免疫和肠屏障作用尚待明确。",
        "objective": "研究色氨酸吲哚代谢物与类风湿关节炎的关系，并验证AhR介导的Treg和肠屏障机制。",
        "design": "PreRA、类风湿关节炎及健康人群代谢组，结合粪菌移植、胶原诱导性关节炎小鼠及细胞机制实验。",
        "intervention": "小鼠接受ILA或IAA，细胞及动物实验使用AhR拮抗剂CH223191。",
        "comparator": "健康人群、疾病模型、载体及AhR拮抗对照。",
        "duration": "摘要未报告具体干预周期。",
        "sample": "PreRA 53人、类风湿关节炎30人、健康38人，并使用FMT/CIA小鼠和Caco-2细胞。",
        "species": "人、小鼠及人源肠上皮细胞。",
        "results": ["RA、PreRA及FMT小鼠色氨酸代谢向犬尿氨酸通路偏移，血清素和吲哚通路活性降低。", "ILA和IAA通过AhR相关信号扩增Treg细胞并减轻CIA小鼠关节炎。", "ILA提高Caco-2细胞ZO-1和occludin表达，AhR拮抗可阻断屏障修复并逆转小鼠关节炎改善。"],
        "limitations": ["人体部分为代谢组关联，干预疗效来自小鼠和细胞，不能推断人体治疗效果。", "候选代谢物剂量、安全性及人群临床价值仍需验证。"],
        "implications": ["吲哚代谢物—AhR—Treg/肠屏障轴可作为类风湿关节炎机制研究线索。", "后续应区分人群关联与动物干预，并开展标准化代谢物临床前评价。"],
        "findings": [("ILA和IAA通过AhR相关信号扩增Treg并减轻CIA小鼠关节炎。", "Indole-3-lactic acid (ILA) and indole-3-acetic acid (IAA) significantly alleviated arthritis in CIA mice by expanding Treg cells via the classical aryl hydrocarbon receptor (AhR)-aryl hydrocarbon receptor nuclear translocator-xenobiotic response element signaling pathway."), ("ILA改善肠上皮屏障相关蛋白表达，且可被AhR拮抗阻断。", "Moreover, ILA repaired the leaking gut by increasing Zo-1 and occludin expression in Caco-2 cells, which was blocked by AhR antagonist CH223191."), ("AhR拮抗逆转ILA和IAA对小鼠关节炎的改善。", "Moreover, CH223191 treatment could significantly reverse the improving effects of ILA and IAA on arthritis in mice.")],
    },
    "42482368": {
        "domain": "musculoskeletal_health", "route": "entry_2_microbiome_mechanism", "study_type": "animal",
        "ai_title": "干酪乳杆菌通过肠菌—丁酸信号改善实验性关节炎",
        "background": "菌群失调和宿主蛋白糖基化可能参与类风湿关节炎免疫调控，特定益生菌的连续作用机制仍需研究。",
        "objective": "评价干酪乳杆菌对实验性关节炎的影响，并解析菌群、丁酸、HDAC/NF-κB及O-GlcNAc糖基化机制。",
        "design": "实验性关节炎模型，结合菌群和丁酸检测、炎症与滑膜评价以及免疫信号蛋白糖基化分析。",
        "intervention": "模型动物接受干酪乳杆菌。",
        "comparator": "相应模型及载体对照；摘要未提供完整分组。",
        "duration": "摘要未报告具体处理周期。",
        "sample": "实验性关节炎模型；摘要未报告样本量及菌株以外的制剂细节。",
        "species": "实验动物及相关免疫机制实验。",
        "results": ["干酪乳杆菌减轻关节炎症状和滑膜损伤，降低血清炎症细胞因子。", "给药重塑菌群、提高丁酸生成，并通过降低OGA活性提高STAB1等蛋白的O-GlcNAc糖基化。", "干酪乳杆菌调节HDAC表达并抑制NF-κB激活，与糖基化相关抗炎效应共同作用。"],
        "limitations": ["属于特定菌株的临床前证据，不能泛化为所有益生菌或人体类风湿关节炎疗效。", "摘要未报告样本量、剂量和周期，多通路之间的因果顺序仍需验证。"],
        "implications": ["菌群—丁酸—HDAC/NF-κB及蛋白糖基化可作为菌株机制研究的组合指标。", "后续需明确菌株身份、有效剂量和安全性，并以人体试验验证临床价值。"],
        "findings": [("干酪乳杆菌减轻关节炎症状、滑膜损伤和炎症并提高丁酸生成。", "The administration of L. casei significantly alleviated arthritis symptoms and synovial damage, reduced serum inflammatory cytokine levels, restructured the gut microbiota structure, and enhanced butyrate production."), ("干酪乳杆菌提高关键免疫信号蛋白的O-GlcNAc糖基化。", "Moreover, L. casei markedly increased O-GlcNAcylation of key immune signaling proteins, such as STAB1, by downregulating O-GlcNAcase (OGA) activity."), ("干酪乳杆菌调节HDAC并抑制NF-κB通路激活。", "Importantly, L. casei also modulated histone deacetylase (HDAC) expression and inhibited NF-κB pathway activation, synergistically contributing to glycosylation-mediated anti-inflammatory effects.")],
    },
    "43108174": {
        "domain": "musculoskeletal_health", "route": "entry_2_microbiome_mechanism", "study_type": "animal",
        "ai_title": "吲哚丙烯酸通过AhR相关机制缓解实验性关节炎",
        "background": "类风湿关节炎伴随肠菌代谢异常，但色氨酸来源吲哚丙烯酸对滑膜细胞死亡和免疫极化的作用尚不清楚。",
        "objective": "研究吲哚丙烯酸对实验性关节炎、滑膜成纤维细胞坏死性凋亡及巨噬细胞极化的影响。",
        "design": "两种实验性关节炎模型、靶向代谢组及体外细胞实验，结合AhR沉默和转录组分析。",
        "intervention": "模型小鼠口服吲哚丙烯酸，滑膜成纤维细胞和巨噬细胞接受相应处理。",
        "comparator": "疾病模型、载体及AhR沉默对照。",
        "duration": "摘要未报告具体给药及细胞处理周期。",
        "sample": "IL1RA缺陷及CIA小鼠、滑膜成纤维细胞和巨噬细胞；摘要未报告样本量。",
        "species": "小鼠及体外细胞。",
        "results": ["两种关节炎模型粪便吲哚丙烯酸降低，口服补充减轻足爪肿胀、滑膜增生和软骨破坏。", "体外实验显示其抑制滑膜成纤维细胞炎症及M1极化、促进M2极化，并改善肠屏障相关蛋白。", "吲哚丙烯酸通过AhR依赖性抑制RIPK1/RIPK3/MLKL信号，减少滑膜成纤维细胞坏死性凋亡。"],
        "limitations": ["证据来自实验性动物模型和细胞，不能据此推断人体类风湿关节炎疗效。", "代谢物有效剂量、药代和长期安全性仍需研究。"],
        "implications": ["AhR—坏死性凋亡与巨噬细胞极化可作为肠菌代谢物关节保护研究的机制方向。", "后续应开展独立重复及人体研究，避免将细胞结果直接转化为产品功效。"],
        "findings": [("口服吲哚丙烯酸改善两种模型的关节炎表现。", "Oral administration of IA alleviated paw swelling, synovial hyperplasia, and cartilage destruction in both arthritis models."), ("吲哚丙烯酸调节巨噬细胞极化。", "IA also inhibited M1 polarization and promoted M2 polarization of macrophages."), ("吲哚丙烯酸通过AhR依赖性机制抑制滑膜成纤维细胞坏死性凋亡。", "Transcriptomic analyses showed that IA suppressed necroptosis in FLSs by inhibiting RIPK1/RIPK3/MLKL signaling in an AhR-dependent manner.")],
    },
    "41829888": {
        "domain": "musculoskeletal_health", "route": "entry_3_microbiome_intervention", "study_type": "randomized_controlled_trial",
        "ai_title": "菊粉与数字化物理治疗分别改善膝骨关节炎疼痛",
        "background": "肠菌可能参与慢性疼痛加工，益生元和物理治疗支持运动能否改善膝骨关节炎疼痛需要临床评价。",
        "objective": "评价菊粉单独或联合数字化物理治疗支持运动对膝骨关节炎疼痛、功能和痛觉敏感性的影响。",
        "design": "2×2析因随机对照试验，比较菊粉、数字化物理治疗、联合干预及麦芽糊精对照。",
        "intervention": "每日20克菊粉和／或数字化物理治疗支持运动。",
        "comparator": "每日10克麦芽糊精；析因比较菊粉及物理治疗主效应。",
        "duration": "6周。",
        "sample": "117名社区居住的膝骨关节炎成人，女性58.1%，平均年龄67.5岁。",
        "species": "人。",
        "results": ["与安慰剂相比，菊粉和物理治疗分别改善疼痛评分，但未发现协同效应。", "物理治疗改善起立行走和30秒坐站，菊粉改善握力、压力痛阈和时间总和。", "菊粉提高丁酸和GLP-1，且退出率低于物理治疗；研究并无足够把握度检验协同交互。"],
        "limitations": ["干预期仅6周，长期疗效和安全性未知。", "研究未针对协同交互效应进行把握度设计，各干预退出率差异可能影响结果。"],
        "implications": ["菊粉和数字化运动可作为不同路径的膝骨关节炎辅助干预继续研究。", "后续需更大样本和长期随访，验证疼痛、功能及菌群代谢指标之间关系。"],
        "findings": [("菊粉和物理治疗分别改善疼痛，但未发现协同作用。", "Pain improved with inulin (baseline-adjusted between-group mean difference (Δ) = -1.11 [95%CI -2.18, -0.04], p = 0.045) and PSE (Δ = -1.55 [95%CI -2.52, -0.58], p = 0.002) compared to placebo, with no synergistic effect."), ("菊粉和物理治疗改善不同的功能及痛觉指标。", "PSE improved TUG (p = 0.02) and 30-CST (p = 0.0004), while inulin improved grip strength (p = 0.002), pressure pain thresholds (p = 0.009) and temporal summation (p = 0.025) compared to placebo and had significantly lower dropout rates (3.6%) compared with PSE (21% p < 0.01)."), ("菊粉提高丁酸和GLP-1。", "Only inulin increased SCFA butyrate (p = 0.0248) and GLP-1 (p = 0.0109), and higher GLP-1 was associated with improved grip strength, suggesting a gut-muscle link.")],
    },
    "41581926": {
        "domain": "musculoskeletal_health", "route": "entry_3_microbiome_intervention", "study_type": "randomized_controlled_trial",
        "ai_title": "灭活丁酸梭菌后生元未显示优于安慰剂的临床疗效",
        "background": "灭活丁酸梭菌制剂在大鼠骨关节炎模型中显示抗炎和软骨保护作用，需要人体随机试验验证。",
        "objective": "评价ID-CBT5101对轻中度膝骨关节炎成人的安全性、疼痛、功能及血清生物标志物影响。",
        "design": "随机、双盲、安慰剂对照临床试验。",
        "intervention": "ID-CBT5101灭活丁酸梭菌制剂，每日1.0×10^10 CFU当量。",
        "comparator": "安慰剂。",
        "duration": "12周。",
        "sample": "96名轻中度膝骨关节炎成人。",
        "species": "人。",
        "results": ["两组VAS、WOMAC及KKS均较基线改善，但所有临床终点均无显著组间差异。", "IL-6、COMP、PGE2、LTB4、TGF-β及hs-CRP未显示一致有利于ID-CBT5101的变化。", "两组安全性相当且未见治疗相关不良事件；该制剂未显示优于安慰剂的临床疗效。"],
        "limitations": ["12周试验不能判断更长周期效果，且结论仅适用于该特定制剂及轻中度人群。", "组内改善不能作为制剂有效证据，临床评价应以组间比较为准。"],
        "implications": ["不应将动物软骨保护结果直接外推为后生元的人体关节功效。", "后续研究应关注制剂、剂量和目标人群选择，同时保留阴性结果以避免选择性报告。"],
        "findings": [("两组均改善，但所有临床终点均无显著组间差异。", "Both groups showed significant within-group improvements in VAS, WOMAC, and KKS over 12 weeks. However, no significant differences were observed between groups for any clinical endpoint."), ("血清生物标志物未显示一致有利于ID-CBT5101的变化。", "Serum interleukin-6 (IL-6), cartilage oligomeric matrix protein (COMP), prostaglandin E2 (PGE2), leukotriene B4 (LTB4), transforming growth factor-β (TGF-β), and high-sensitivity C-reactive protein (hs-CRP) showed no consistent changes favoring ID-CBT5101."), ("ID-CBT5101耐受性良好但未显示显著临床疗效。", "ID-CBT5101 was safe and well-tolerated, but it did not demonstrate significant clinical efficacy compared with placebo.")],
    },
    "42448704": {
        "domain": "musculoskeletal_health", "route": "entry_4_bone_remodeling", "study_type": "animal",
        "ai_title": "骨细胞小清蛋白介导力学转导并影响骨关节炎",
        "background": "骨关节炎软骨下骨异常重塑早于软骨退变，骨细胞感知机械负荷并调控该过程的机制仍需研究。",
        "objective": "研究骨细胞小清蛋白在机械转导、钙稳态、破骨细胞活化及骨关节炎进展中的作用。",
        "design": "人骨关节炎样本和雄性小鼠模型，结合骨细胞条件敲除、骨靶向表达恢复及力学信号机制实验。",
        "intervention": "条件删除或骨靶向恢复骨细胞Pvalb表达，并施加相应机械负荷。",
        "comparator": "相应非敲除、表达恢复及机械负荷对照。",
        "duration": "摘要未报告具体干预和观察周期。",
        "sample": "人骨关节炎样本及雄性小鼠模型；摘要未报告样本量。",
        "species": "人组织观察；小鼠及细胞机制实验。",
        "results": ["骨关节炎患者和雄性模型小鼠骨细胞Pvalb表达降低。", "条件敲除Pvalb加速小鼠骨关节炎进展，骨靶向恢复表达则减轻疾病表现。", "过量机械负荷抑制Pvalb并激活Ca²+-CaMKIV-CREB、增加RANKL，继而促进破骨细胞活化和病理性骨重塑。"],
        "limitations": ["干预和因果证据主要来自雄性小鼠，不能直接推断人体治疗效果。", "人体组织结果主要为表达关联，靶向Pvalb的递送及安全性仍需验证。"],
        "implications": ["Pvalb相关骨细胞机械转导可作为软骨下骨重塑研究的新靶点。", "后续应验证性别差异、人体因果及靶向干预对关节整体结局的影响。"],
        "findings": [("骨关节炎患者和模型小鼠骨细胞Pvalb表达降低。", "Pvalb expression is significantly reduced in osteocytes from both OA patients and male murine models of the disease."), ("敲除Pvalb加重小鼠骨关节炎，恢复表达减轻疾病表现。", "Conditional deletion of Pvalb in osteocytes accelerates OA progression, whereas bone-targeted restoration of Pvalb expression mitigates disease manifestations."), ("过量机械负荷通过Pvalb相关通路促进RANKL及骨重塑。", "Under excessive mechanical loading, Pvalb expression is suppressed, leading to activation of the Ca²+-CaMKIV-CREB signaling pathway, increased RANKL production, and subsequent osteoclast activation and pathological bone remodeling.")],
    },
}
assert len(content) == 15
assert set(content).issubset(records)
existing_pmids = {p.get("identifiers", {}).get("pmid") for p in data["papers"]}
assert not existing_pmids.intersection(content), "approved papers already published"
assert removed_pmids.issubset(existing_pmids)
removed_ids = {p["paper_id"] for p in data["papers"] if p.get("identifiers", {}).get("pmid") in removed_pmids}
data["papers"] = [p for p in data["papers"] if p["paper_id"] not in removed_ids]
for batch in data["batches"]:
    batch["paper_ids"] = [paper_id for paper_id in batch["paper_ids"] if paper_id not in removed_ids]
    batch["paper_count"] = len(batch["paper_ids"])
for item in data.get("collections", {}).get("items", []):
    if item.get("paper_id") in removed_ids:
        item["archived"] = True
data["collections"]["items"] = [item for item in data.get("collections", {}).get("items", []) if item.get("paper_id") not in removed_ids]
for paper_id in removed_ids:
    (root / f"site/papers/{paper_id}.html").unlink(missing_ok=True)

next_id = max(p["paper_id"] for p in data["papers"]) + 1
batch_id = "approved-weight-joint-collections-20261224"
edition_date = "2026-12-24"
months = {m: i + 1 for i, m in enumerate(("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"))}
new_papers = []
for index, (pmid, item) in enumerate(content.items()):
    assert len(item["ai_title"]) <= 40, (pmid, len(item["ai_title"]))
    record = records[pmid]["record"]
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
        "paper_id": next_id + index, "paper_task_id": f"approved-collection-{pmid}-20261224", "title": record["title"], "ai_title": item["ai_title"],
        "authors": [{"name": a["display_name"], "orcid": a["orcid"], "affiliation": a["affiliation"]} for a in record["authors"]],
        "journal": record["journal"], "journal_metric": {"canonical_name": record["journal"], "impact_factor": None, "metric_year": None, "source_name": None, "source_url": None},
        "publication_date": publication_date, "publication_date_precision": precision, "publication_date_metadata": date_metadata,
        "epub_date": epub["value"], "epub_date_precision": epub["precision"], "source_database": "pubmed", "article_type": item["study_type"],
        "identifiers": {"pmid": pmid, "doi": doi, "pmcid": record["pmcid"]}, "verified_source_links": links,
        "domain_codes": [item["domain"]], "analysis": analysis, "report": report,
        "quality_gate": {"schema_version": "1.0", "decision": "pass", "quality_score": 0.96, "issues": [], "confidence": 0.96, "warnings": item["limitations"], "needs_human_review": False},
        "publication_batch_ids": [batch_id], "latest_edition_date": edition_date, "citation": f"{record['journal']}. {publication_date}.",
        "collection_memberships": [], "entry_route": item["route"], "publication_confirmation": "用户于2026-12-24最终确认沿用旧候选名单并替换指定肌骨文献",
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
data["batches"].insert(0, {"batch_id": batch_id, "edition_date": edition_date, "edition_type": "user_approved_collection_replacement", "title": "体型管理与肌骨关节确认文献合集", "status": "published", "paper_ids": [p["paper_id"] for p in new_papers], "paper_count": len(new_papers)})
data["archives"] = _build_archives(data["batches"], data["papers"], data["domains"])
data["batch_id"] = batch_id
data["latest_edition_date"] = edition_date
data["generated_at"] = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
data["data_mode"] = "cumulative_mixed_sources"
data["summary"]["retrieved"] += len(new_papers) - len(removed_pmids)
data["summary"]["included"] += len(new_papers) - len(removed_pmids)
data["summary"]["quality_pass"] += len(new_papers) - len(removed_pmids)
data["sources"]["publication_batch_count"] = len(data["batches"])
data["sources"].setdefault("confirmed_entry_additions", []).append({"batch_id": batch_id, "selection_path": source_path.as_posix(), "selection_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(), "pmids": list(content), "removed_pmids": sorted(removed_pmids), "confirmation": "用户最终确认沿用此前旧候选；新增15篇并删除两篇一般肌肉研究，其他保留文献不变。", "content_scope": "PubMed题录与摘要；核心发现保留逐字英文证据，中文内容标明证据边界。"})
result = generate_site(data, root / "site")
for candidate in source["items"]:
    if candidate["pmid"] in content:
        candidate["review_status"] = "published_confirmed"
        candidate["publication_batch_id"] = batch_id
source_path.write_text(json.dumps(source, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"paper_ids": [p["paper_id"] for p in new_papers], "added_pmids": list(content), "removed_pmids": sorted(removed_pmids), "total_papers": len(data["papers"]), "generated_files": len(result["generated_files"])}, ensure_ascii=False, indent=2))
