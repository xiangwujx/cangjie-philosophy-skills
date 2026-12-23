# -*- coding: utf-8 -*-
"""孟德斯鸠《论法的精神》：老扁平卡 -> SKILL.md 目录格式（补卡迁移）
运行：python C:\\cj\\phil\\tools\\gen_montesquieu.py
"""
import os
import shutil

ROOT = r"C:\cj\phil\books\montesquieu-spirit-of-laws"
BOOK = "查理·路易·孟德斯鸠《论法的精神》"
BASE = "Paul Janet 编订法文第二版选本（巴黎 Librairie Ch. Delagrave，1892；Project Gutenberg #27573），非完整三十一卷本"
DATE = "2026-12-24"

def render(card, kind="book"):
    num = "\n".join(f"{k+1}. {s}" for k, s in enumerate(card["e"]))
    disc = "\n".join(f"- {x}" for x in card["disc"])
    rel = "\n".join(f"- `{x}`" for x in card["related"])
    return f"""---
name: {card['name']}
description: |
  {card['desc']}
source_book: {card.get('book', BOOK)}
source_chapter: {card['chapter']}
tags: [{card['tags']}, cangjie]
related_skills: [{', '.join(card['related'])}]
---

# {card['title']}

## R — 原文 / 原著方法论资源

{card['r']}

— 以上为底本卷章主题的中文转述或转述·推断，不是逐字引文；不得将当代操作步骤反向归为原著原文。

## I — 方法论骨架

{card['i']}

## A1 — 原著中的应用

{card['a1']}

## A2 — 触发场景

{card['a2']}

## E — 可执行步骤

{num}

**预期产出**：{card['out']}

**判停条件**：{card['stop']}

## B — 边界

{card['b']}

### 使用纪律

{disc}

## 相关 Skills

{rel}

## 审计信息

- **V1 来源定位**：以底本卷章锚点定位；R 段为中文转述或转述·推断。
- **V2 可执行性**：含触发条件、步骤、预期产出与判停条件。
- **V3 边界审查**：区分原著原意、编者层（导论/注释）与迁移应用。
- **底本**：{BASE}
- **蒸馏日期**：{DATE}
"""

CARDS = [
 dict(name="cangjie-montesquieu-law-as-relations", slug="law-as-relations",
  title="「法即关系」：把条文放回关系网里定位",
  desc="当需要解释「这条法律为何长成这样」而不是复述条文时使用：关系核——法是从事物性质产生的必然关系，须放回政体、气候、经济、宗教、风俗的关系网中定位；判据是「一条法律＋至少三组关系＋每组的作用机制」。适用于制度成因分析、立法评估、比较法研究。不适用于只做条文释义与效力检索的任务（按法解释学流程）。英文触发：law as relations.",
  chapter="第一卷《论法的一般关系》及序言", tags="montesquieu,relations,method",
  related=["cangjie-montesquieu-multifactor-context","cangjie-montesquieu-historical-comparative-law","cangjie-montesquieu-laws-and-principles-fit"],
  r="选本开篇把法界定为「从事物性质产生的必然关系」，并把法律研究置于政体、自然、经济、宗教、风俗与历史的关系结构中。",
  i="一条法律的精神不在条文里，在它牵动的那张关系网里。",
  a1="第一卷确立关系式定义，此后各卷分别从政体、气候、贸易、宗教、风俗侧面演示这种分析（选本可见第一至五卷及多卷摘录）。",
  a2="被问到「为什么这里的法是这样」「同样的法搬过去为何走样」，而不是「法条写了什么」。",
  e=["写清法律所调整的对象、主体与社会关系。","列出它嵌入的政体、经济、宗教、风俗、历史条件。","为每组关系写一句作用机制，而不是只并列因素。","区分必要条件、促进因素、限制因素与偶然背景。","提出可检验的解释，并预判它在另一情境下的差异。","自查单因决定、循环论证、以结果充原因。"],
  out="关系清单、机制说明、可检验解释、反例预案。",
  stop="只求条文释义时改走解释学流程，不做关系重建。",
  b="关系分析不等于一切因素同等重要：入选因素须有机制与证据，否则退化为罗列。",
  disc=["R 段为选本正文与摘录的中文转述。","每组关系须落到机制句。","结论须标注选本版本边界。"]),

 dict(name="cangjie-montesquieu-nature-principle-dual", slug="nature-principle-dual",
  title="政体性质与政体原则：双层辨析",
  desc="当要判断一个政体的「结构」与「动力」是否错位时使用：双层核——政体性质（谁统治、权力如何组织）与政体原则（靠何种情感维系）必须分开描述再对齐；判据是「一条性质表述＋一条原则表述＋一处协调或冲突」。适用于政体分析、制度诊断、历史政治比较。不适用于把德性、荣誉、恐惧当作现代心理测量变量的量化研究。英文触发：nature and principle of government.",
  chapter="第二卷、第三卷", tags="montesquieu,government,principle",
  related=["cangjie-montesquieu-government-typology","cangjie-montesquieu-laws-and-principles-fit","cangjie-montesquieu-corruption-diagnosis"],
  r="第二、三卷区分政体的性质与原则：共和政体关联德性，君主政体关联荣誉，专制政体关联恐惧。",
  i="先问权力怎么摆，再问人靠什么跟着走。",
  a1="选本以政体性质解释法律结构，以政体原则解释制度何以运转或崩坏。",
  a2="面对一个体制，说不清它是「结构问题」还是「人心问题」。",
  e=["描述权力由谁掌握、如何产生、如何分配。","据此判定政体性质，暂不做价值评价。","识别维系该政体的情感、信念或行为动力。","制度规则与社会心理分栏记录，不混作一谈。","检验制度安排支持其原则，还是造成结构性冲突。","用历史材料判断原则是否已漂移。"],
  out="性质判定、原则判定、协调或冲突点各一条。",
  stop="缺制度事实材料时停在描述层，不给原则判定。",
  b="德性、荣誉、恐惧是类型化概念，不是可直接测量的心理变量；现代应用须另找经验指标。",
  disc=["R 段为第二、三卷主题转述。","性质与原则须分别落句。","原则判定不是道德褒贬。"]),

 dict(name="cangjie-montesquieu-government-typology", slug="government-typology",
  title="共和、君主、专制：理想类型比较",
  desc="当要把多个政体放上同一张比较表而不被国名误导时使用：类型核——按权力组织判定其接近共和、君主或专制，共和国再分民主与贵族；判据是「权力组织描述＋理想类型归属＋偏离说明」。适用于政治制度比较、历史政体辨析、混合体制识别。不适用于仅凭国名、宪法名称或意识形态标签给政体分类的任务。英文触发：government typology.",
  chapter="第二卷、第三卷", tags="montesquieu,typology,comparison",
  related=["cangjie-montesquieu-nature-principle-dual","cangjie-montesquieu-institutional-typology-method","cangjie-cross-book-montesquieu-aristotle"],
  r="第二、三卷提出三类政体及其亚型，以权力组织形式而非名义制度作为分类依据。",
  i="类型是尺子，不是邮票。",
  a1="选本以共和、君主、专制三分展开法律与教育的比较，并在共和国内部区分民主与贵族。",
  a2="面前的体制四不像，名称与实际权力结构对不上。",
  e=["确定比较对象的权力组织与统治规则。","判定其接近哪一种理想类型。","共和国中再辨民主与贵族形式。","比较统治者、法律、等级与公民参与的关系。","标注混合、转型或偏离之处。","把类型判断与规范评价分开写。"],
  out="归属结论、亚型判断、偏离清单。",
  stop="只有名义制度描述时，先补权力组织事实再分类。",
  b="现实政体常为混合结构，类型只提供分析坐标，不构成对国家或民族的本质定性。",
  disc=["R 段为第二、三卷转述。","分类依据须是权力组织。","规范评价另起一段。"]),

 dict(name="cangjie-montesquieu-laws-and-principles-fit", slug="laws-and-principles-fit",
  title="法律与政体原则的协调审查",
  desc="当要评估一批法律是否「配得上」其政体运转逻辑时使用：协调核——法律或强化、或削弱、或扭曲政体原则；判据是「原则表述＋法律指向＋强化/削弱/扭曲的判定」。适用于立法体系体检、制度激励一致性评估、改革方案副作用预判。不适用于把「与政体原则一致」当作正当性证明的论证。英文触发：laws and government principles.",
  chapter="第四卷、第五卷", tags="montesquieu,legislation,coherence",
  related=["cangjie-montesquieu-nature-principle-dual","cangjie-montesquieu-education-civic-formation","cangjie-montesquieu-corruption-diagnosis"],
  r="第四、五卷讨论法律如何与政体原则相配：教育、刑罚、奢侈、妇女地位等立法须与维系政体的情感同向。",
  i="法律若与维系政体的情感反向拉扯，制度就会空转。",
  a1="选本以教育法、奢侈法、刑事立法为例，展示法律与政体原则同向或错位造成的后果。",
  a2="新出一批法规，想知道它们彼此打架还是同向。",
  e=["写出政体性质与原则。","列出待评估法律各自规范的行为与制度环节。","逐条判定它强化、削弱还是扭曲原则。","检查法律之间的激励是否一致。","推演法律变更对公民行为与权力运行的影响。","给出协调方案并标副作用。"],
  out="一致性矩阵、冲突条目、协调方案。",
  stop="原则本身正当性存疑时，先做独立正当性审查。",
  b="与政体原则协调不等于正当：原则本身仍须受权利与正义原则审查。",
  disc=["R 段为第四、五卷转述。","每条法律须单独判定方向。","协调建议须附副作用。"]),

 dict(name="cangjie-montesquieu-education-civic-formation", slug="education-civic-formation",
  title="教育、法律与公民品格的形成",
  desc="当要分析教育制度如何塑造公民品格、并反过来支撑或瓦解政治秩序时使用：形成核——家庭、学校、法律、习俗四条渠道共同塑造服从、参与与判断能力；判据是「目标品格＋四渠道作用＋正式教育与实际激励的落差」。适用于教育政策评估、公民教育设计、组织文化塑造。不适用于把孟德斯鸠历史语境下的教育论述直接当作现代教育政策结论。英文触发：education and civic formation.",
  chapter="第四卷", tags="montesquieu,education,civic",
  related=["cangjie-montesquieu-laws-and-principles-fit","cangjie-montesquieu-laws-mores-manners-boundary","cangjie-cross-book-montesquieu-rousseau"],
  r="第四卷论教育与政体原则的配合：不同政体的教育目标不同，家庭、学校与习俗共同塑造公民。",
  i="教育不只灌输内容，它造出体制需要的那种人，也可能造出它受不了的人。",
  a1="选本比较共和国、君主国与专制国的教育取向，指出教育方式与政体原则的对应。",
  a2="要判断一套教育安排究竟在培养哪种公民。",
  e=["写明政体希望培养的公民行为与公共能力。","分列家庭、学校、法律、习俗各自的教育作用。","找出正式教育内容与实际制度激励之间的落差。","考察教育方式对服从、参与、责任、判断的影响。","评估它形成独立判断，还是复制权力结构。","比较教育目标与个体发展、平等、自由的张力。"],
  out="目标品格画像、四渠道作用表、落差清单。",
  stop="只谈课程内容不谈制度激励时，分析未完成。",
  b="原著教育论述有强烈历史语境，不能当作现代教育政策的经验结论。",
  disc=["R 段为第四卷转述。","四渠道须分别落句。","现代应用须补经验研究。"]),

 dict(name="cangjie-montesquieu-multifactor-context", slug="multifactor-context",
  title="多因素情境解释：从因素清单到机制",
  desc="当要解释某制度为何在特定社会形成、又为何在别处不同时使用：情境核——建立政体、地理、气候、经济、宗教、人口、风俗、历史的因素清单，再筛出有机制的少数；判据是「因素清单＋机制筛选＋反例对照」。适用于制度成因研究、跨地区比较、政策适配评估。不适用于把「列了很多因素」当作解释完成的做法。英文触发：multifactor contextual analysis.",
  chapter="第一卷及全书总体研究方法", tags="montesquieu,context,causation",
  related=["cangjie-montesquieu-law-as-relations","cangjie-montesquieu-climate-geography-caution","cangjie-montesquieu-historical-comparative-law"],
  r="全书以第一卷的关系式定义为方法纲领，逐卷以不同因素侧面解释法律差异。",
  i="因素列得越多越像解释，其实越像逃避解释。",
  a1="选本第一至五卷及多卷摘录分别以政体、气候、贸易、宗教、风俗解释立法差异。",
  a2="要说清「为什么这里是这样、那里不是」，而不是列举一切差别。",
  e=["界定法律问题与研究范围。","建立因素清单：政体、地理、气候、经济、宗教、人口、风俗、历史。","筛出与问题有明确机制关联的因素，其余降为背景。","分析因素之间的交互与时间先后。","找反例与对照社会的材料。","区分因果解释、相关关系与规范判断。"],
  out="因素清单、入选因素及机制、反例检验结果。",
  stop="入选因素说不出机制，就退回重筛。",
  b="情境解释容易滑向决定论，须保留制度选择与政治行动的空间。",
  disc=["R 段为第一卷与全书方法转述。","因素须有机制句。","因果、相关、规范须分栏。"]),

 dict(name="cangjie-montesquieu-climate-geography-caution", slug="climate-geography-caution",
  title="气候、地理与制度：把环境降为条件变量",
  desc="当遇到「气候/地理决定制度差异」这类说法需要检验时使用：条件核——环境只能通过生产、交通、疾病、人口等中介起作用，且会被技术与制度改写；判据是「环境变量＋中介机制＋制度反证」。适用于历史地理分析、区域差异解释、环境决定论批评。不适用于把气候直接读作民族性格或法律差异之因的推论。英文触发：climate geography and law.",
  chapter="第十四、十五卷节选及第一卷方法论", tags="montesquieu,climate,geography",
  related=["cangjie-montesquieu-multifactor-context","cangjie-montesquieu-law-as-relations","cangjie-montesquieu-historical-comparative-law"],
  r="选本第十四、十五卷摘录讨论气候与法律、奴役制度的关系，第一卷方法论则要求把自然条件置于关系网中。",
  i="气候不会直接写法律，它只通过人能看见的中介下手。",
  a1="选本以气候解释身体气质、习俗与奴役制度的分布，同时并列制度与历史条件，未作单因归结。",
  a2="听到「南方热所以专制」「靠海所以自由」这类断言。",
  e=["明确环境变量及其测量或史料依据。","写出中介机制：生产方式、交通、疾病负担、人口分布。","检验技术、贸易、制度是否改写了环境影响。","比较相似环境下的不同制度、不同环境下的相似制度。","排除由气候直跳民族性格再跳法律的推论。","把环境定位为条件变量之一。"],
  out="变量定义、中介链条、反证比较、定位结论。",
  stop="中介机制缺失时，不下环境影响的结论。",
  b="选本呈现的是历史性气候理论，其生理学预设已过时，现代应用须换用当代经验研究。",
  disc=["R 段为选本节录转述。","必须写中介机制。","不得把原著结论当现代科学结论。"]),

 dict(name="cangjie-montesquieu-laws-mores-manners-boundary", slug="laws-mores-manners-boundary",
  title="法律、风俗与礼仪：三条规范的边界",
  desc="当争议行为该由法律管、由习俗管还是不该强制时使用：边界核——区分法律、风俗、礼仪的制定主体、执行方式与制裁形式，再判法律介入的必要与限度；判据是「规范归属＋执行机制＋强制与否的理由」。适用于立法必要性论证、社会规范冲突处理、移风易俗评估。不适用于以「尊重习俗」为由为不公正习俗辩护。英文触发：laws mores and manners.",
  chapter="第十九卷节选及第一卷总体论述", tags="montesquieu,mores,manners",
  related=["cangjie-montesquieu-laws-and-principles-fit","cangjie-montesquieu-education-civic-formation","cangjie-montesquieu-legal-transplant-fit"],
  r="第十九卷摘录讨论法律、风俗与礼仪的区别及其相互影响，指出立法者不得随意以法律改造风俗。",
  i="法律能改条文，改不了人心，除非人心本已松动。",
  a1="选本区分法律、风俗、礼仪三者的效力来源，并讨论中国式礼俗与立法的关系。",
  a2="一件事该写进法条，还是交给习惯去管，说不清。",
  e=["界定争议行为受法律、风俗还是礼仪约束。","识别三者的制定主体、执行方式与制裁形式。","分析法律是否依赖社会习惯才能生效。","检查法律强行改变风俗可能引发的抵抗与副作用。","辨认风俗中可能存在的支配、歧视与不平等。","判定哪些规范应由法律保护、限制或保持非强制。"],
  out="规范归属表、强制程度建议、风险清单。",
  stop="习俗本身侵犯基本权利时，停止「不干预」结论。",
  b="尊重社会习俗不等于接受不公正习俗：协调须受基本权利与正义原则约束。",
  disc=["R 段为第十九卷摘录转述。","三者须分别定位。","非强制建议须说明理由。"]),

 dict(name="cangjie-montesquieu-liberty-separation-of-powers", slug="liberty-separation-of-powers",
  title="政治自由与权力制约：从职能分立到实质制衡",
  desc="当要评估一个体制是否真正保障政治自由，而不只是宣称分权时使用：制衡核——政治自由不是任意行动，而是免于任意权力侵害的安全；须看立法、行政、司法由谁行使、如何相互制约；判据是「自由定义＋职能归属＋制约机制＋形式与实质之差」。适用于宪制评估、权力监督设计、机构改革审查。不适用于把孟德斯鸠对英国制度的观察当作现代分权设计图的引用。英文触发：political liberty and separation of powers.",
  chapter="第十一卷节选", tags="montesquieu,liberty,separation",
  related=["cangjie-cross-book-montesquieu-locke","cangjie-cross-book-montesquieu-us-constitution","cangjie-montesquieu-corruption-diagnosis"],
  r="第十一卷摘录把政治自由界定为免受任意权力侵害的安全，并论证立法、行政、司法须分立且相互制约。",
  i="自由不是没人管，是没人能任意管你。",
  a1="选本以英国制度为观察对象，说明职能合一如何导致权力滥用、自由何以丧失。",
  a2="要判断「分权」是写在纸上的，还是落在机构与程序里的。",
  e=["界定政治自由，区分它与任意行动、无限许可。","识别立法、行政、司法等国家职能。","查明各职能由谁行使，是否存在权力集中。","考察权力之间的制约、参与与责任机制。","追踪制度安排如何影响公民安全。","对照现实制度，识别形式分立与实质制衡的差异。"],
  out="自由定义、职能归属表、制约机制清单、差距判定。",
  stop="只有机构图而无程序与追责材料时，判定为待核。",
  b="孟德斯鸠对英国制度的观察不是现代分权的完整设计图，须结合原文语境与制度演变。",
  disc=["R 段为第十一卷摘录转述。","自由须先定义再评估。","形式与实质分栏。"]),

 dict(name="cangjie-montesquieu-historical-comparative-law", slug="historical-comparative-law",
  title="法律的历史比较：可比性与不可移植条件",
  desc="当要比较不同时代或社会的法律制度时使用：比较核——先选可比的法律问题，再分别还原历史条件与制度机制，最后区分可迁移原则与不可移植条件；判据是「可比问题＋双向还原＋机制解释＋移植判定」。适用于比较法研究、制度史考察、法律移植评估。不适用于以某一文明经验为默认尺度的比较。英文触发：historical comparative law.",
  chapter="第一卷及全书比较研究方法", tags="montesquieu,comparison,history",
  related=["cangjie-montesquieu-legal-transplant-fit","cangjie-montesquieu-multifactor-context","cangjie-montesquieu-institutional-typology-method"],
  r="全书以跨社会、跨时代的材料比较法律差异，第一卷方法论要求把法律放回各自的关系结构。",
  i="比较不是并列，是把两边的条件都摆出来再问为什么不同。",
  a1="选本大量援引罗马、法国、英国、中国、日本与伊斯兰世界的材料互证。",
  a2="要做制度对照表，却又怕对照出来的是名称巧合。",
  e=["选择可比的法律问题，而不是比较制度名称。","分别还原各自的历史条件、政治结构与社会关系。","辨认规则的相同点与差异点。","解释差异背后的制度机制与历史路径。","检查是否存在借鉴、传播或权力关系影响。","总结可迁移原则与不可移植的情境条件。"],
  out="比较表、双向还原说明、机制解释、移植判定。",
  stop="一边历史条件缺失时，只做描述对照，不给因果结论。",
  b="比较研究不能抹平历史差异，也不能把某一文明的经验设为默认尺度。",
  disc=["R 段为全书比较方法转述。","须双向还原。","不得以单方尺度评判。"]),

 dict(name="cangjie-montesquieu-criminal-law-punishment", slug="criminal-law-punishment",
  title="刑法、刑罚与程序：权力滥用的检查点",
  desc="当要审查刑罚制度是否沦为权力工具时使用：审查核——区分实体刑法、程序规则、证据认定与刑罚执行，检查明确性、适度性与相称性；判据是「罪名依据＋程序保障＋刑罚比例＋权力用途判定」。适用于刑事立法评估、司法程序审查、刑罚改革讨论。不适用于把选本节录当作原著完整刑法理论的引用。英文触发：criminal law and punishment.",
  chapter="第六卷节选", tags="montesquieu,criminal,punishment",
  related=["cangjie-montesquieu-liberty-separation-of-powers","cangjie-montesquieu-laws-and-principles-fit","cangjie-montesquieu-slavery-domination-critique"],
  r="第六卷摘录讨论犯罪定义、刑罚轻重、审判形式与政体的关系，主张刑罚应与行为危害相称并受程序约束。",
  i="看一个政体怎么罚人，就知道它怕什么、想吓谁。",
  a1="选本对比不同政体下的刑罚宽严与审判形式，指出严刑与专制倾向的关联。",
  a2="一份刑事草案摆在桌上，要判断它是否过度。",
  e=["明确犯罪定义及其法律依据。","区分实体刑法、程序规则、证据认定与刑罚执行。","检查刑罚是否明确、适度且与危害相称。","分析司法裁量空间与程序保障。","检验刑罚是维护公共安全，还是压制工具。","比较不同政体下刑罚制度与权力结构的关系。"],
  out="四层审查表、比例性判定、风险提示。",
  stop="程序材料缺失时，不下「程序保障充分」的结论。",
  b="选本仅提供第六卷节选，具体结论须核对完整原文及现代刑法与人权标准。",
  disc=["R 段为第六卷节录转述。","四层须分别审查。","现代标准须另引。"]),

 dict(name="cangjie-montesquieu-corruption-diagnosis", slug="corruption-diagnosis",
  title="政体腐化与制度失衡诊断",
  desc="当制度看起来还在运转、但公共性正在流失时使用：腐化核——政体腐化始于原则衰退：权力被私利、派系或财富支配，参与、约束与责任机制弱化；判据是「原初原则＋衰退迹象＋失衡传导链」。适用于制度退化诊断、组织衰败分析、反腐机制评估。不适用于未经指标化就把「腐化」当作经验事实的判断。英文触发：corruption of government.",
  chapter="第八卷节选", tags="montesquieu,corruption,institution",
  related=["cangjie-montesquieu-nature-principle-dual","cangjie-montesquieu-liberty-separation-of-powers","cangjie-montesquieu-laws-and-principles-fit"],
  r="第八卷摘录论政体原则的腐化：共和国因德性丧失、君主国因荣誉堕落而败坏，腐化往往从内部原则开始。",
  i="制度不是被推翻的，是被用空的。",
  a1="选本分析不同政体腐化的具体路径，指出原则一变，法律随之失效。",
  a2="机构还在、程序还走，但大家心里都明白它不顶用了。",
  e=["识别政体原有的性质与原则。","确定维系原则的制度与社会条件。","观察公共权力是否被私人利益、派系或财富支配。","分析参与、约束与责任机制是否弱化。","追踪失衡如何逐步改变制度运行，而不只描述结果。","提出恢复约束的路径并审查可行性。"],
  out="原则基线、衰退迹象清单、传导链、修复方案。",
  stop="只有结果性抱怨、没有传导链时，判定为待核。",
  b="政体腐化是规范性与历史性概念，经验使用须先指标化。",
  disc=["R 段为第八卷摘录转述。","须写传导链。","修复方案须评估可行性。"]),

 dict(name="cangjie-montesquieu-economy-commerce-law", slug="economy-commerce-law",
  title="经济、贸易与法律：激励与权力分配",
  desc="当要分析经济制度与法律如何相互塑造时使用：经济核——财产、契约、市场、税收、贸易规则既回应经济条件，也重新分配激励与权力；判据是「经济关系＋法律规则＋激励或权力后果」。适用于财经立法评估、贸易制度史、产权与税收分析。不适用于声称已据选本重建原著全部贸易理论的说法。英文触发：economy commerce and law.",
  chapter="第二十至二十二卷摘录及第一卷框架", tags="montesquieu,economy,commerce",
  related=["cangjie-montesquieu-law-as-relations","cangjie-montesquieu-multifactor-context","cangjie-montesquieu-historical-comparative-law"],
  r="选本第二十至二十二卷摘录讨论贸易、货币、人口与法律的关系，指出商业会改变习俗与国力。",
  i="贸易不只搬货，它搬的是权力和习惯。",
  a1="选本以商业民族与农业国家的对照，说明贸易如何影响法律宽容度与政治结构。",
  a2="一项经济规则出台，要预判它动了谁的奶酪。",
  e=["明确经济活动类型、参与者与利益关系。","识别涉及的财产、契约、市场、税收或贸易规则。","分析法律如何塑造经济激励与权力分配。","考察商业联系是否改变习俗、财富结构与国家能力。","比较不同经济条件下同类法律的运行结果。","与原著其他卷及现代经济史材料交叉核验。"],
  out="利益相关方图、激励分析、权力后果、交叉核验记录。",
  stop="选本覆盖不足的主题，明确标注证据缺口。",
  b="选本对贸易与经济主题覆盖不完整，不能声称已重建原著全部贸易理论。",
  disc=["R 段为第二十至二十二卷摘录转述。","须写激励与权力两条后果。","缺口须标注。"]),

 dict(name="cangjie-montesquieu-religion-political-order", slug="religion-political-order",
  title="宗教与政治法律秩序：三层区分",
  desc="当宗教规范、宗教组织与国家法律相互纠缠时使用：分层核——区分信仰、组织、习俗与国家法律，再看各自的作用机制与强制边界；判据是「三层区分＋作用机制＋强制边界判定」。适用于宗教事务立法评估、政教关系研究、多元社会秩序设计。不适用于以节选代替孟德斯鸠完整宗教理论的引用。英文触发：religion and political order.",
  chapter="第二十四、二十五卷摘录", tags="montesquieu,religion,order",
  related=["cangjie-montesquieu-laws-mores-manners-boundary","cangjie-montesquieu-liberty-separation-of-powers","cangjie-montesquieu-multifactor-context"],
  r="第二十四、二十五卷摘录讨论宗教与国家法律的关系，主张宗教规范与民事法律各有其域，并反对以刑法强制信仰。",
  i="信仰归信仰，秩序归秩序，混起来两样都坏。",
  a1="选本比较不同宗教与政体的配合方式，指出宗教可支撑亦可扰乱政治秩序。",
  a2="一份涉及宗教事务的规定，说不清它在管信仰还是管行为。",
  e=["区分宗教信仰、宗教组织、宗教习俗与国家法律。","识别宗教对社会团结、道德规范与政治权威的作用机制。","检查国家是否以法律强制信仰或限制宗教实践。","分析宗教多样性与公共秩序之间的制度安排。","区分历史描述、宗教评价与法律规范判断。","结合完整原文与现代宗教自由原则复核。"],
  out="三层区分表、作用机制、强制边界判定。",
  stop="只谈教义不谈制度安排时，分析未完成。",
  b="选本仅有部分摘录，不得将节选当作孟德斯鸠完整的宗教理论。",
  disc=["R 段为第二十四、二十五卷摘录转述。","三层须分别落句。","评价与规范判断分开。"]),

 dict(name="cangjie-montesquieu-slavery-domination-critique", slug="slavery-domination-critique",
  title="奴役与支配：解释与正当化必须分开",
  desc="当讨论奴役、依附或极端支配制度的成因与评价时使用：批判核——历史解释不构成正当化；须识别支配关系、剥离成因而审查辩护论证；判据是「支配关系描述＋成因解释＋辩护论证的独立审查」。适用于制度性支配研究、劳动与人身依附分析、历史制度批判。不适用于任何为奴役或人身占有提供辩护的用途。英文触发：slavery and domination critique.",
  chapter="第十五卷节选", tags="montesquieu,slavery,domination",
  related=["cangjie-montesquieu-climate-geography-caution","cangjie-montesquieu-criminal-law-punishment","cangjie-montesquieu-law-as-relations"],
  r="第十五卷摘录列举为奴役制度辩护的种种理由并逐一驳斥，指出奴役违背自然法与人道。",
  i="说清奴役怎么来的，不能顺带说它该在。",
  a1="选本驳斥以气候、战争、买卖、宗教为奴役辩护的论证。",
  a2="遇到「历来如此」「条件所限」式的制度辩护。",
  e=["识别被支配者与支配者的法律身份与权力关系。","把成因解释与道德评价分成两栏。","检查气候、经济、战争、殖民、法律各自的作用。","分析制度如何剥夺人格、自由、财产与救济能力。","以平等与自由原则审查任何辩护论证。","标记原作者文本中的历史偏见与论证局限。"],
  out="支配关系描述、成因栏、评价栏、辩护审查结论。",
  stop="任何以解释替代正当化的推论，一律退回。",
  b="解释奴役制的历史形成绝不构成其正当化；须明确反对将人作为财产与工具。",
  disc=["R 段为第十五卷节录转述。","解释与评价分栏。","不得为支配关系提供辩护。"]),

 dict(name="cangjie-montesquieu-legal-transplant-fit", slug="legal-transplant-fit",
  title="法律移植与适配性审查",
  desc="当要把一套制度从一个社会搬到另一个社会时使用：移植核——规则依赖政体、习俗、经济与行政条件；须判定哪些机制可迁移、哪些绑定特定历史；判据是「规则及其原环境＋依赖条件＋可迁移/不可迁移判定＋试点设计」。适用于立法借鉴、制度引进、组织规则移植。不适用于以「情境不同」为借口拒绝普遍权利标准。英文触发：legal transplant and fit.",
  chapter="第一卷序言、第四至第五卷及比较方法", tags="montesquieu,transplant,institution",
  related=["cangjie-montesquieu-historical-comparative-law","cangjie-montesquieu-laws-mores-manners-boundary","cangjie-montesquieu-laws-and-principles-fit"],
  r="选本序言批评立法者以本国规则强加于异域，主张法律须与所处条件相配。",
  i="好制度不是好零件，换个机箱未必装得上。",
  a1="选本以法国借鉴罗马法、欧洲观察东方制度为例，指出移植须审查条件差异。",
  a2="有人拿着别国的成功经验要照搬。",
  e=["界定拟移植规则及其原始制度环境。","识别规则依赖的政体、习俗、经济与行政条件。","比较目标社会与来源社会的关键差异。","判断哪些机制可迁移、哪些依赖特定历史条件。","预测实施成本、利益分配变化与非预期后果。","设计试点、反馈与修正机制。"],
  out="依赖条件清单、可迁移判定、成本预判、试点方案。",
  stop="目标社会关键事实不清时，先做条件调查。",
  b="情境适配不能成为拒绝普遍权利标准的借口。",
  disc=["R 段为序言与比较方法转述。","须列依赖条件。","试点须留修正口。"]),

 dict(name="cangjie-montesquieu-institutional-typology-method", slug="institutional-typology-method",
  title="制度比较框架的搭建与检验",
  desc="当要自建一套可用的制度比较框架时使用：框架核——先定比较单位与问题，再立维度（权力来源、组织方式、参与、责任、制约），用理想类型初步分类后以历史案例检验；判据是「单位＋维度＋类型＋反例修订」。适用于政治制度比较、组织形态研究、跨国制度评估。不适用于把类型当作对国家或民族的本质判断。英文触发：comparative institutional typology.",
  chapter="第二、三卷及第十一卷节选", tags="montesquieu,typology,framework",
  related=["cangjie-montesquieu-government-typology","cangjie-montesquieu-historical-comparative-law","cangjie-cross-book-montesquieu-aristotle"],
  r="选本以政体三分与权力职能分析示范了类型化比较：先立类型，再以历史材料修订。",
  i="没有维度的比较，只是把材料摆在一起。",
  a1="选本先设政体类型，再以各国材料检验与细分，形成民主、贵族、君主、专制的谱系。",
  a2="要搭建一张能反复用的制度对照表。",
  e=["确定比较单位与比较问题。","建立权力来源、组织方式、参与、责任、制约等维度。","用理想类型做初步分类。","检查现实制度的混合形态与内部差异。","以历史案例验证分类的解释力。","说明类型的适用范围、反例与修订条件。"],
  out="比较框架、初始分类、检验记录、修订说明。",
  stop="维度不足三个时，框架不足以支撑比较结论。",
  b="类型是分析工具，不是对国家或民族的本质判断。",
  disc=["R 段为第二、三、十一卷转述。","维度须明列。","须写反例与修订。"]),

 dict(name="cangjie-montesquieu-textual-layer-audit", slug="textual-layer-audit",
  title="选本、导论与注释：文本分层审计",
  desc="当使用的版本含编者导论、节选、注释或电子转录时使用：分层核——原著正文、编者导论、编辑注释、转录说明须分别标识，缺卷与节录须记录；判据是「版本信息＋层次标注＋缺卷记录」。适用于古籍与译本引证、二手材料审查、引用规范核对。不适用于把选本或导论观点当作作者原话引用。英文触发：textual layer audit.",
  chapter="Paul Janet 导论、原著序言、正文与注释", tags="montesquieu,textual,audit",
  related=["cangjie-montesquieu-law-as-relations","cangjie-montesquieu-climate-geography-caution","cangjie-montesquieu-religion-political-order"],
  r="本项目底本为 Paul Janet 编订的 1892 年法文选本，含导论、注释与多卷摘录，题名页标注 Livres I-V，电子文本另收若干卷摘录。",
  i="先分清谁在说话，再决定这句能用来证明什么。",
  a1="选本本身的编排即是一例：正文、导论、注释与摘录混排，须逐层标识。",
  a2="要引用一句「孟德斯鸠说」，却不确定它来自正文还是编者导论。",
  e=["核对作者、编者、版本、出版信息与目录。","分开标识原著正文、编者导论、编辑注释与电子转录说明。","记录每条主张所在的卷章与文本层次。","检查是否缺卷、跳章、节录或重排。","不把编者观点归于原作者，不把选本当作全集。","对无法确认的内容标记待核验。"],
  out="版本档案、层次标注、缺卷清单。",
  stop="层次无法确认时，该项结论降级为待核验。",
  b="文本层次与版本边界是研究结论的一部分，引用时不可省略。",
  disc=["R 段为底本著录信息转述。","每条主张须标层次。","缺卷须明列。"]),
]

CROSS = [
 dict(name="cangjie-cross-book-montesquieu-rousseau", slug="montesquieu-rousseau",
  title="孟德斯鸠与卢梭：制度制衡与人民主权",
  desc="当要比较「制度如何限制权力」与「主权如何归属人民」两条正当性思路时使用：对置核——孟德斯鸠以政体性质、原则、关系与制衡解释秩序，卢梭以社会契约、公意、主权与政府解释正当性；判据是「两造各自概念＋正当性来源对比＋互补与张力」。适用于政治哲学比较、宪制正当性讨论、主权与制度设计研究。不适用于把公意等同于政体原则、把分权等同于人民主权。英文触发：Montesquieu and Rousseau.",
  chapter="跨书目：孟德斯鸠《论法的精神》与卢梭《社会契约论》", tags="cross-book,montesquieu,rousseau",
  book="跨书目：孟德斯鸠《论法的精神》× 让-雅克·卢梭《社会契约论》",
  related=["cangjie-montesquieu-nature-principle-dual","cangjie-montesquieu-liberty-separation-of-powers","cangjie-montesquieu-education-civic-formation"],
  r="本卡为比较研究框架：一方从制度条件解释自由如何被保障，一方从契约与公意解释统治如何获得正当性；两端概念分属不同问题域。",
  i="一个问「怎么摆才不出暴政」，一个问「凭什么由它来统治」。",
  a1="孟德斯鸠以政体原则与权力制约解释秩序稳定；卢梭以公意与主权不可转让解释正当性来源，并批评代议与分权安排。",
  a2="讨论「分权还是人民主权」时两套语言互不相让。",
  e=["重建孟德斯鸠的政体性质、原则、法律关系与制衡论证。","重建卢梭的契约、公意、主权与政府论述。","分别写出两者的正当性来源与制度判断。","比较制度条件论与主权归属论的互补点。","标出冲突点：代表制、分权、规模与德性。","列出未解决问题，不强求统一框架。"],
  out="双栏概念表、正当性对比、互补与冲突清单。",
  stop="两造原文均未落实到位时，停止比较结论。",
  b="不可将公意等同于政体原则，也不可把权力分立直接等同于人民主权。",
  disc=["R 段为比较框架说明，不是任一原著的转述。","两造须分别重建。","差异不得被框架抹平。"]),

 dict(name="cangjie-cross-book-montesquieu-locke", slug="montesquieu-locke",
  title="孟德斯鸠与洛克：权利限制与结构限制",
  desc="当要比较两种限制权力的路径——权利与同意 vs 结构与制衡时使用：双路径核——洛克以自然权利、同意、财产与政府解体论证设限，孟德斯鸠以政体原则与职能分立设限；判据是「两种设限逻辑＋制度落点对比＋交集与空隙」。适用于宪政理论比较、权利保障机制设计、政府边界讨论。不适用于把洛克的自然权利与孟德斯鸠的政治自由当作同一概念。英文触发：Montesquieu and Locke.",
  chapter="跨书目：孟德斯鸠《论法的精神》与洛克《政府论》下篇", tags="cross-book,montesquieu,locke",
  book="跨书目：孟德斯鸠《论法的精神》× 约翰·洛克《政府论》下篇",
  related=["cangjie-montesquieu-liberty-separation-of-powers","cangjie-montesquieu-law-as-relations","cangjie-cross-book-montesquieu-us-constitution"],
  r="本卡为比较框架：洛克从权利与信托关系推出政府边界，孟德斯鸠从权力组织推出自由的制度条件。",
  i="一个给权力画红线，一个给权力装齿轮。",
  a1="洛克以财产权、同意与反抗权界定政府权限；孟德斯鸠以职能分立与相互制约保障公民安全。",
  a2="要设计既讲权利又讲结构的约束方案。",
  e=["重建洛克的自然权利、同意、财产、立法权与政府解体论证。","重建孟德斯鸠的政体、政治自由与制衡分析。","比较两者限制权力的理论起点。","对照各自的制度落点：权利清单 vs 机构安排。","分析权利理论与制度结构如何互补。","标出各自盲点：执行机制 vs 权利内容。"],
  out="两造论证骨架、制度落点对照、互补与盲点。",
  stop="缺少任一端原典支撑时，只做概念对照，不下结论。",
  b="洛克的自然权利与孟德斯鸠的政治自由并非同一概念。",
  disc=["R 段为比较框架说明。","两造概念须分别界定。","不得混用术语。"]),

 dict(name="cangjie-cross-book-montesquieu-us-constitution", slug="montesquieu-us-constitution",
  title="孟德斯鸠与美国宪法：影响、改造与偏离",
  desc="当要追踪一种制度思想如何进入文本与判例时使用：传播核——思想影响、文本设计与司法解释须分层，相似不等于因果；判据是「思想要点＋文本条款＋制宪史证据＋判例偏离」。适用于宪制史研究、制度影响溯源、比较宪法。不适用于仅凭思想相似就断言直接因果的论证。英文触发：Montesquieu and the US Constitution.",
  chapter="跨书目：孟德斯鸠《论法的精神》与美国宪法文本及解释", tags="cross-book,montesquieu,constitution",
  book="跨书目：孟德斯鸠《论法的精神》×《美利坚合众国宪法：分析与解释》",
  related=["cangjie-montesquieu-liberty-separation-of-powers","cangjie-cross-book-montesquieu-locke","cangjie-montesquieu-institutional-typology-method"],
  r="本卡为比较框架：一端是十八世纪的分权学说，一端是成文宪法及其注释传统，中间须经制宪史与判例才能连起来。",
  i="思想走进文本，要经过制宪者的手和法官的嘴。",
  a1="美国宪法以部门权限与制约安排落实分权，注释传统持续讨论其边界；孟德斯鸠的相关论述常被引为背景。",
  a2="有人把某条宪法设计直接归功于某位哲学家。",
  e=["提炼孟德斯鸠关于职能分配与自由保障的论证。","识别宪法文本中的部门权限与制约条款。","查制宪辩论与原始文献，确认实际引用与改造。","追踪判例如何吸收、偏离或重解相关思想。","区分思想影响、文本设计与司法解释三层。","标出证据缺口与不可断言处。"],
  out="三层证据表、影响判定、缺口清单。",
  stop="缺制宪史证据时，只称「思想相似」，不断言因果。",
  b="思想相似不等于直接因果影响，须有制宪史与原始文献证据。",
  disc=["R 段为比较框架说明。","三层须分开举证。","不得以相似代因果。"]),

 dict(name="cangjie-cross-book-montesquieu-aristotle", slug="montesquieu-aristotle",
  title="孟德斯鸠与亚里士多德：政体分类与制度目的",
  desc="当要比较古典与近代政体理论时使用：谱系核——亚里士多德以共同利益与德性目的分类，孟德斯鸠以权力组织与维系原则分类；判据是「分类依据对比＋规范目标对比＋稳定性解释对比」。适用于政治思想史研究、政体理论教学、分类方法检讨。不适用于把古典六政体与孟德斯鸠三类政体一一对应。英文触发：Montesquieu and Aristotle.",
  chapter="跨书目：孟德斯鸠《论法的精神》与亚里士多德《政治学》", tags="cross-book,montesquieu,aristotle",
  book="跨书目：孟德斯鸠《论法的精神》× 亚里士多德《政治学》",
  related=["cangjie-montesquieu-government-typology","cangjie-montesquieu-institutional-typology-method","cangjie-montesquieu-nature-principle-dual"],
  r="本卡为比较框架：古典分类以统治目的与德性为轴，近代分类以权力组织与运行原则为轴。",
  i="同一批政体，一个按目的排名，一个按结构分型。",
  a1="亚里士多德以共同利益区分正体与变态，并论政体混合与稳定；孟德斯鸠以性质与原则解释法律与政体的配合。",
  a2="要把古代政体论与近代政体论放在一张表上。",
  e=["重建亚里士多德的政体分类与共同利益标准。","重建孟德斯鸠的性质与原则双层分析。","比较两者的分类依据。","比较规范目标：德性完善 vs 自由保障。","比较对制度稳定性的解释。","标出不可对应之处与翻译风险。"],
  out="分类依据对照表、规范目标对照、稳定性解释对照。",
  stop="两端概念未经界定即对照时，先做术语澄清。",
  b="不能把古典政体分类与孟德斯鸠三类政体直接一一对应。",
  disc=["R 段为比较框架说明。","分类依据须并列。","术语差异须标明。"]),

 dict(name="cangjie-cross-book-montesquieu-marx", slug="montesquieu-marx",
  title="孟德斯鸠与马克思：法律、社会结构与历史条件",
  desc="当要比较「多因素关系论」与「生产关系决定论」的解释力时使用：解释层次核——孟德斯鸠以关系网并列多因素，马克思以生产关系与阶级结构定位法律；判据是「两套解释层次＋案例检验＋各自盲点」。适用于法社会学比较、制度解释力评估、历史唯物论讨论。不适用于把孟德斯鸠的关系论简化为历史唯物主义或反向归类。英文触发：Montesquieu and Marx.",
  chapter="跨书目：孟德斯鸠《论法的精神》与马克思关于法与国家、社会结构的论述", tags="cross-book,montesquieu,marx",
  book="跨书目：孟德斯鸠《论法的精神》× 卡尔·马克思关于法、国家与社会结构的论述",
  related=["cangjie-montesquieu-law-as-relations","cangjie-montesquieu-multifactor-context","cangjie-montesquieu-economy-commerce-law"],
  r="本卡为比较框架：一端把法律放进多因素关系网，一端把法律放在生产关系与阶级结构中定位。",
  i="一个说法律长在关系网里，一个说法律长在生产关系上。",
  a1="孟德斯鸠以政体、气候、贸易、宗教多线解释立法差异；马克思以生产关系与国家性质解释法律内容。",
  a2="争论「法律是自主的还是被决定的」。",
  e=["界定孟德斯鸠的法律关系网络与多因素分析。","界定马克思关于生产关系、阶级、国家与法律的论证。","比较两者的解释层次与因果方向。","用同一历史案例检验两套解释。","标出各自盲点：结构自主性 vs 经济还原。","给出可并用的分析分工。"],
  out="解释层次对照、案例检验记录、盲点清单。",
  stop="案例证据不足时，只做框架对照。",
  b="不得将孟德斯鸠的多因素关系论简化为历史唯物主义，也不得反向归类。",
  disc=["R 段为比较框架说明。","因果方向须明写。","案例须同一。"]),
]

def write_card(base_dir, card):
    d = os.path.join(base_dir, card["name"])
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "SKILL.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(render(card))
    return d

def main():
    sk = os.path.join(ROOT, "skills")
    cb = os.path.join(ROOT, "cross-book")
    for old in (sk, cb):
        if os.path.isdir(old):
            for fn in os.listdir(old):
                p = os.path.join(old, fn)
                if os.path.isfile(p) and fn.endswith(".md"):
                    os.remove(p)
    for c in CARDS:
        write_card(sk, c)
    for c in CROSS:
        write_card(cb, c)

    lines = ["# 孟德斯鸠《论法的精神》Skill 索引", "",
             f"底本：{BASE}。", "",
             f"## 原著方法论 Skill（{len(CARDS)}）", ""]
    for i, c in enumerate(CARDS, 1):
        lines.append(f"{i}. [{c['title']}](skills/{c['name']}/SKILL.md)")
    lines += ["", f"## 跨书目研究方向（{len(CROSS)}）", ""]
    for i, c in enumerate(CROSS, 1):
        lines.append(f"{i}. [{c['title']}](cross-book/{c['name']}/SKILL.md)")
    lines += ["", f"原著 Skill {len(CARDS)} 个；跨书目研究方向 {len(CROSS)} 个。跨书目条目为研究框架，不表示当前选本已包含相关作者原典或已完成比较论证。", ""]
    with open(os.path.join(ROOT, "SKILL-INDEX.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    print("cards:", len(CARDS), "cross:", len(CROSS))

main()
