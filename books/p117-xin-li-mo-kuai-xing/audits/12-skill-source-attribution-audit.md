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

本轮调用心理学库相关Skills：
- M198 cognitive specificity triage：区分领域特异模块与后天习得的专门技能。
- M214 module-or-learning：防止把自动化学习结果直接当作先天模块。
- M252 architecture-content split：区分认知架构与任务内容。
- M252 five-step cognitive diagnosis：用于检查认知加工环节的边界与依赖。
- M243 perception-inference diagnosis：用于区分输入知觉加工与中央推理。

这些Skills用于交叉审查和现代心理学对照，不作为Fodor原文证据。

## 六、当前处理决定

1. 保留现有12张Skill，不在未取得完整原文时擅自重写。
2. 暂时把1、4、5、6、7、8、9等卡片视为有明确理论主题依据，但其操作步骤仍属项目迁移。
3. 对Skill 2的“九项”计数、Skill 3的“程度论”、Skill 10的“原则上不能”诊断保持待核状态。
4. 不将第三方PDF认定为合法开放全文。
5. 若未获得MIT CogNet授权或其他可读取的完整原文，只保留本轮书目与来源初审，不宣称完成全书核验。
