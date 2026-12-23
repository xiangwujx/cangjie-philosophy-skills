---
name: cangjie-ord-precipice-bound-not-point
description: |
  当你被要求给出一个关键参数（未来规模、需求量、风险值）的确切数字时使用：改报三档——保守、中间、乐观，并说明每档成立条件；结论按档表述而非按点表述；判据是「三档表＋每档条件」。适用于规划编制、项目申报、需求预测、风险评估。不适用于法定报表的必填数值（按报表）。英文触发： bounds, not a point estimate.
source_book: 托比·奥德《深渊》
source_chapter: 叁 3.1 敏感度；叁 3.2
tags: [ord, estimation, cangjie]
related_skills: [cangjie-ord-precipice-weakest-premise-ceiling, cangjie-ord-precipice-zero-sample-inference, cangjie-ord-precipice-number-provenance]
---

# 给区间，不给一个漂亮的确数

## R — 原文 / 原著方法论资源

若 N 实为 10¹⁸，收益降至 10¹⁶ 仍极大；若 N 只是 10¹²，则与常规援助同一量级——结论对 N 的依赖是四个数量级起步，而 N 的估计不确定度远超此（叁 3.1 结构式一）。

— 以上为章节主题的中文转述或转述·推断，不是逐字引文；不得将当代操作步骤反向归为原著原文。

## I — 方法论骨架

一个数说了不算，三个数才说出你的把握。

## A1 — 原著中的应用

解析稿以 N 的三档取值为例说明敏感度，并指出作者的 N 量级【待核实】（叁 3.1）。

## A2 — 触发场景

申报材料必填「预计受益人数」；规划里的「年增长 15%」。

## E — 可执行步骤

1. 定那个关键参数
2. 给三档数值（低／中／高）
3. 为每档写成立条件
4. 按每档算一遍结论
5. 看结论是否跨档反转
6. 对外按档表述并注明条件

**预期产出**：参数、三档、条件、结论分档、反转判断、表述。

**判停条件**：法定报表的必填数值，按报表口径填报并附说明。

## B — 边界

三档不能随意：解析稿要求标不确定度来源；故本卡要求每档写条件（叁 3.1）。

### 使用纪律

- R 段为解析稿对 叁 3.1 的转述。
- 三档都要条件。
- 须查反转。

## 相关 Skills

- `cangjie-ord-precipice-weakest-premise-ceiling`
- `cangjie-ord-precipice-zero-sample-inference`
- `cangjie-ord-precipice-number-provenance`

## 审计信息

- **V1 来源定位**：以解析稿章节锚点定位；R 段为中文转述或转述·推断。
- **V2 可执行性**：含触发条件、步骤、预期产出与判停条件。
- **V3 边界审查**：区分原著原意、当代解释与迁移应用。
- **底本**：托比·奥德《深渊》（解析稿：托比·奥德《深渊》.md）
- **蒸馏日期**：2026-12-23。
