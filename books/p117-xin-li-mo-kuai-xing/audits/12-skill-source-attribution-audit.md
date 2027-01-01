# P117《心理模块性》12项Skill来源归属审计

> 状态：书目、目录与片段初审；未取得可读取的完整英文原著，不能标记为全书原著审计完成。

## 一、目标版本

Jerry A. Fodor, *The Modularity of Mind: An Essay on Faculty Psychology*, MIT Press, 1983, ISBN 0-262-06084-1 / paperback 0-262-56025-9.

中文译本为李丽译《心理模块性》，华东师范大学出版社，2002年，ISBN 9787561731147，152页。中文译本只作术语辅助。

当前源稿LY.md未在GitHub目录或Library中找到。MIT CogNet提供订阅型数字文本；Google Books提供目录和选页；第三方完整PDF授权状态未确认。Open Library有一条错误关联到其他Internet Archive标识符的记录，不能认定已获得合法借阅全文。

## 二、原著章节结构

- Chapter 1: Four Accounts of Mental Structure, p.1
- Chapter 2: A Functional Taxonomy of Cognitive Mechanisms, p.38
- Chapter 3: Input Systems as Modules, p.47
- Chapter 4: Central Systems, p.101
- Chapter 5: Caveats and Conclusions, p.119
- Notes, p.129
- References, p.139

## 三、现有12张Skill的初步来源判断

| # | Skill | 原著位置 | 初步来源判断 |
|---|---|---|---|
| 1 | encapsulation-not-specificity | Chapter 3, Input Systems as Modules | 领域特异性与信息封装是不同性质：前者规定输入域，后者限制加工时可利用的信息。该区分是Fodor模块论核心；当前业务系统类比属于项目迁移。 |
| 2 | nine-diagnostics | Chapter 3 | 输入系统的模块特征清单直接来自Fodor；但当前卡片称“九项”，具体是否把limited central access与informational encapsulation分开计数，必须取得完整正文逐项核验，不能仅凭二手清单确认。 |
| 3 | degree-not-dogma | Chapter 3及Chapter 5 | “模块性是刻度而非门槛”目前更像项目解释。须核对Fodor是否明确将模块性定义为程度概念，还是仅指出模块特征可能并非全部满足。 |
| 4 | input-vs-central | Chapters 3–4 | 输入系统与中央系统的区分是全书核心结构；Fodor认为输入系统具有模块性，而中央系统难以满足模块条件。把它迁移为软件/组织前端与中枢的分层属于项目类比。 |
| 5 | isotropy-test | Chapter 4, Central Systems | 中央系统的各向同性问题是作者明确讨论的核心：原则上，任何已有信念或信息都可能与当前假设的确认有关。具体“检验流程”是项目操作化。 |
| 6 | quinean-test | Chapter 4 | Quinean confirmation/holism与中央系统的确认问题直接相关；卡片把它转成“什么观察支持另一解释”的步骤，属于项目级论证测试。 |
| 7 | forced-not-voluntary | Chapter 3 | 输入系统的强制性/自动运作是模块特征之一；“叫停试验”是项目级操作化，不能把能否凭意志停止当作单一判据。 |
| 8 | shallow-output | Chapter 3 | 模块输出的浅表性是作者列举的特征之一；把它迁移成界面只展示结论、隐藏内部过程，是软件/管理设计类比，不是Fodor的原方法。 |
| 9 | architecture-before-content | Chapter 2, A Functional Taxonomy of Cognitive Mechanisms | Fodor区分心理机制的功能架构与传统横向能力分类；“先做架构分析，再填内容”的流程是项目级迁移。 |
| 10 | limit-diagnosis | Chapter 5, Caveats and Conclusions | 作者讨论模块理论的解释边界及中央系统的困难；把“暂时不会”与“原则上不能”做成普遍诊断表，是项目级方法，须核对原文论证是否支持这种强区分。 |
| 11 | transfer-to-systems | 全书概念的跨域迁移 | 将认知模块理论迁移到组织、软件和制度系统，不是Fodor在本书中提出的应用方法；必须标为项目级类比，并说明类比边界。 |
| 12 | three-claim-types | 全书阅读方法 | 将论述分为定义、经验事实和方法论判断，是本项目的阅读审计工具，不是Fodor的原著方法。 |

## 四、初步来源分类

### 作者明确提出或直接讨论的理论资源
- 领域特异性与信息封装的区别。
- 输入系统与中央系统的区分。
- 输入系统的强制性、快速性、浅输出等模块特征。
- 中央系统的各向同性和Quinean确认问题。
- 心理机制的功能分类和垂直/模块式组织。

### 项目级操作化或跨域迁移
- 将模块特征变成业务架构检查清单。
- 用“叫停试验”单独判断模块性。
- 将浅输出迁移为软件界面设计。
- “架构先于内容”的管理流程。
- 将理论限制分成暂时与原则上两类的诊断表。
- 组织/软件迁移。
- 定义、经验、方法三类主张标签。

### 需要全文核验的重点
1. 九项模块特征的准确数目和具体项目。
2. “模块性是刻度，不是门槛”是否为Fodor明确主张。
3. limited central access与informational encapsulation是否在原文中分别列项。
4. Quinean/Isotropy论证的适用范围和作者的结论强度。
5. Fodor对中央系统不可模块化的论证，是否是原则性判断还是当时理论/科学条件下的限制。

## 五、跨学科Skills调用

本轮实际读取心理学仓库 `xiangwujx/cangjie-psych-skills` 中两张M214 Skill：

- `cangjie-m214-module-or-learning`（《心智探奇》）：把“领域特异性/通用性”与“先天规格/发展形成”分成两个独立维度，形成四格判断；提醒不能因能力领域特异就推断它必然先天，也不能把模块化直接等同于不可训练。用于审查Fodor九项特征中的发展速度与顺序，防止把发展特征简化为先天论。
- `cangjie-m214-compatible-vs-supporting`（《心智探奇》）：区分预测性支持、判别性结构证据、相容性证据与事后叙事。用于审查Fodor模块论中的经验支持强度，避免把某现象“与模块假说相容”说成已证明模块存在。

两张Skill属于Steven Pinker《心智探奇》的方法资源，不作为Fodor原著证据；本轮用于交叉审查。原审计中列出的M198认知特异性卡与本书模块论关系较弱，不再列为本轮实际调用依据。

## 六、当前处理决定

1. 保留现有12张Skill；本轮逐卡检查后，已修正关键概念混用和来源归属。
2. Skill 2九项特征、Skill 3程度性、Skill 5/6的各向同性与Quinean整体性已由作者1985年自述和SEP条目交叉支持。
3. Skill 7强制运作与Skill 8浅表输出已校正，避免与信息封装或界面设计混为一谈。
4. Skill 9—12中的通用管理流程、跨域迁移和阅读审计明确标为项目级操作化。
5. 1983年专著完整正文仍未取得，不将第三方PDF认定为合法开放全文，不宣称完成全书逐页核验。


## 七、本轮新增证据与已解决问题（2027-01-01）

### 7.1 福多本人1985年Précis

Jerry A. Fodor, “Précis of *The Modularity of Mind*,” *Behavioral and Brain Sciences* 8 (1985): 1–42。可读取文本：
https://media.pluto.psy.uconn.edu/Fodor%20modularity%20precis%20w%20comment.pdf

该文由福多本人撰写，是对1983年专著论点的作者自述性摘要，不等同于专著全文，但可作为一手辅助材料。核读确认：
- 感知加工可以是推理性的，同时仍受信息封装约束（pp.1–3）。
- 信息封装是模块的核心性质；其他心理特征形成特征簇（p.3）。
- 输入系统通常快速、强制、浅表、封装且领域特异；高级思维过程则更慢、更整体且通常非封装（pp.3–4）。
- 反驳知觉模块论的经验研究须证明背景信息确实影响知觉加工，且须排除后知觉判断偏差等替代解释（pp.4–5）。

### 7.2 Stanford Encyclopedia of Philosophy

Philip Robbins, “Modularity of Mind,” *Stanford Encyclopedia of Philosophy*, substantive revision 2025-07-08：
https://plato.stanford.edu/entries/modularity-mind/

该条目明确列出Fodor (1983)九项模块特征：领域特异性、强制运作、有限中央可及性、快速加工、信息封装、浅表输出、固定神经架构、特征性特定损伤模式、特征性发展速度与顺序。它还解释“to some interesting extent”意味着模块性是程度性的特征簇概念，不是九项等权的必要充分条件；并区分信息封装（限制信息流入）与有限中央可及性（限制信息流出）。

条目还重建Fodor关于中央系统的论证：信念固定具有各向同性和Quinean整体性，不能由信息封装系统完成；因此中央系统不具Fodor意义上的模块性。此为权威二手解释，不替代原著。

### 7.3 对原审计的修正

- Skill 2“九项”数目已由SEP对Fodor (1983)的明确归纳确认，不再列为未知。
- Skill 3“模块性是程度概念”有Fodor原著p.37的直接引文及SEP解释支持；应避免把它误写成九项等权打分量表。
- Skill 5/6的各向同性与Quinean整体确认论证有SEP对Fodor原著pp.105、107–108的明确引述。
- Skill 1中“领域特异性≠信息封装”的区分得到Fodor本人1985年Précis的直接支持。
- Skill 7/8所依赖的强制运作、浅表输出特征也得到Fodor本人1985年Précis的重述支持。

## 八、现阶段待核边界与处理决定

1. 1983年英文原著完整正文仍未取得，不能声称全书逐章核验。
2. 现有卡片中每个具体执行步骤是否准确对应原书例证，仍须逐卡核对。
3. “叫停试验”“浅输出界面设计”“架构先于内容”、组织/软件迁移等操作步骤应保留为项目级操作化，不冒充Fodor提出的原方法。
4. 对中央系统的结论须保留Fodor的论证范围，不泛化成对所有时代、所有研究路线的永久否定。
5. 保留现有12张Skill；后续审计明确区分1983年原著、福多1985年作者自述、SEP等二手解释及项目级操作化。不将第三方PDF认定为合法开放全文。
