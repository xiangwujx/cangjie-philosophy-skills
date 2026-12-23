---
name: cangjie-fodor-modularity-encapsulation-not-specificity
description: |
  当有人用「这块业务专门有人管」证明它已模块化时使用：分开两条——领域特异性（只处理特定输入）与信息封装（内部加工不受全局知识影响）；二者常被混为一谈；判据是「两栏判定＋一个反例」。适用于组织分工、系统架构、流程设计、产品功能划分。不适用于纯人员编制安排（按编制）。英文触发： domain-specific is not encapsulated.
source_book: 杰里·福多《心理模块性》
source_chapter: 一 层2；三 2 理论突破
tags: [fodor, architecture, cangjie]
related_skills: [cangjie-fodor-modularity-nine-diagnostics, cangjie-fodor-modularity-input-vs-central, cangjie-fodor-modularity-transfer-to-systems]
---

# 「只管一类输入」不等于「关起门来算」

## R — 原文 / 原著方法论资源

模块的判别特征包含领域特异性（只处理特定输入域）与信息封装（内部加工不可被全局知识通达）两项；二者不是同一件事——可以满足前者而不满足后者（一 层2；三 2 理论突破）。

— 以上为章节主题的中文转述或转述·推断，不是逐字引文；不得将当代操作步骤反向归为原著原文。

## I — 方法论骨架

专管一件事，也可以随时被别处的消息改主意。

## A1 — 原著中的应用

解析稿把概念层任务定为：能用自己话解释每一概念、各举一例一反例，并说明它不是什么（一 层2）。

## A2 — 触发场景

设了专窗却仍要层层请示；功能独立但共享一个随时可改的全局配置。

## E — 可执行步骤

1. 写下那个「已分工」的单元
2. 栏一：它只处理什么输入
3. 栏二：它的加工会不会被外部信息改动
4. 找一个「特异但不封装」的例子
5. 判断它究竟是哪种
6. 据此设计一条改进

**预期产出**：单元、两栏、反例、判定、改进。

**判停条件**：纯编制与岗位职责安排，按编制文件办。

## B — 边界

福多自己强调程度问题：解析稿指出模块性有程度之别；故本卡按刻度判而不按有无判（三 2 理论突破）。

### 使用纪律

- R 段为解析稿对 一 层2、三 2 的转述。
- 须找反例。
- 须按程度判。

## 相关 Skills

- `cangjie-fodor-modularity-nine-diagnostics`
- `cangjie-fodor-modularity-input-vs-central`
- `cangjie-fodor-modularity-transfer-to-systems`

## 审计信息

- **V1 来源定位**：以解析稿章节锚点定位；R 段为中文转述或转述·推断。
- **V2 可执行性**：含触发条件、步骤、预期产出与判停条件。
- **V3 边界审查**：区分原著原意、当代解释与迁移应用。
- **底本**：杰里·福多《心理模块性》（解析稿：杰里·福多《心理模块性》LY.md）
- **蒸馏日期**：2026-12-23。
