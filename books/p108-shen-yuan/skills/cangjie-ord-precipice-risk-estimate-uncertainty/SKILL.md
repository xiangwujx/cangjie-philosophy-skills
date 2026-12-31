---
name: cangjie-ord-precipice-risk-estimate-uncertainty
description: |
  当评估低频、高后果、缺少历史样本的风险时使用：明确区分经验频率、专家判断、模型输出与主观概率；同时检查参数不确定性和模型/论证本身可能出错的风险；用数量级表达并公开证据限制，不把估计包装成测量值。
source_book: Toby Ord, Rafaela Hillerbrand and Anders Sandberg, "Probing the Improbable" (2008); Toby Ord, The Precipice (2020)
source_chapter: The Precipice, Chapters 3–6 (book attribution pending full-text verification); 2008 paper, abstract and methodology
tags: [ord, probability, uncertainty, risk-estimation, cangjie]
related_skills: [cangjie-ord-precipice-existential-catastrophe-criterion]
---

# 低频高后果风险估计：把概率判断与模型可信度分开

## R — 作者研究方法资源

奥德与合作者指出：专家根据模型给出的极低概率，通常隐含着“理论、模型和计算论证本身正确”的条件。如果论证自身出错的可能性，比模型计算出的事件概率还大，那么这个极低概率就不可靠。该问题不同于单纯的参数不确定性，也涉及模型结构和论证可靠性。

奥德在解释《深渊》的“六分之一”估计时也明确表示，这不是他期待所有读者都能从书中证据推导出的客观频率，而是他对本世纪人类长期潜力被毁损概率的个人最佳判断；其主要来源包括工程大流行病、人工智能及未知风险。

**来源边界**：模型不确定性方法来自Ord、Hillerbrand与Sandberg 2008年合著论文；“六分之一”的主观估计性质来自奥德本人对本书的访谈。不得把2008年论文的完整方法说成《深渊》独有的方法。

## I — 方法论骨架

风险概率的可信度，不只取决于参数取值，还取决于产生概率的理论、模型、数据和计算链条是否可靠。将“事件概率”与“估计论证出错的可能性”分开审查。

## A1 — 作者研究中的应用

- 对低概率、高后果事件，不能因为模型给出极小概率就停止审查。
- 应检查理论假设、模型结构、计算过程及参数。
- 对缺乏历史频率的存在性风险，需承认估计带有主观判断，不得伪装成统计测量。
- 奥德给出的“六分之一”应标为作者的综合判断，而非已观测频率或科学共识。

## A2 — 触发场景

当报告或决策者引用“百万分之一”“六分之一”“专家估计”等极端风险数字，尤其事件缺少历史样本、模型不确定性很高时调用。

## E — 执行步骤

1. **标注数字性质**：经验频率、统计估计、模型计算、专家判断或个人主观概率。
2. **拆开估计链条**：列出理论假设、模型结构、输入参数、数据来源和计算过程。
3. **检查参数不确定性**：改变关键参数，观察结果变化。
4. **检查模型不确定性**：提出可能错误的结构假设、遗漏机制和替代模型。
5. **检查论证可靠性**：估计模型或推导链本身出错的可能性，判断它是否足以淹没所报告的极小概率。
6. **采用相称精度**：只有在证据支持时才给点估计；否则用数量级、范围或定性等级，并明确其依据。
7. **写明修正条件**：指出什么新数据、模型检验或理论进展会改变当前判断。

**预期产出**：数字性质、估计链、参数不确定性、模型不确定性、证据等级、暂定结论和更新条件。

**判停条件**：若模型可靠性不足以支撑所报精度，停止报告精确小数，改为范围或“目前无法可靠估计”。

## B — 边界

- 主观概率不等于任意猜测；必须说明判断依据与推理链。
- 模型不确定性不能简单折算成一个统一误差项，需具体说明模型可能错在哪里。
- 数量级表达也可能误导；不能用“数量级正确”掩盖证据缺口。
- 本卡综合作者合著论文与其对《深渊》估计的公开解释，是跨文本方法重建，不是对《深渊》完整章节的逐字蒸馏。

## 来源与版本

- Toby Ord, Rafaela Hillerbrand and Anders Sandberg, “Probing the Improbable: Methodological Challenges for Risks with Low Probabilities and High Stakes” (2008), arXiv:0810.5515.
- Toby Ord, interview on *The Precipice* with 80,000 Hours: explanation of the subjective status and basis of the one-in-six estimate.
- 书籍来源边界见本项目 SOURCE-ACCESS.md。

## 使用纪律

- 先分清“概率数值”与“论证可信度”。
- 参数不确定性与模型不确定性分别记录。
- 主观判断明确署名，不伪装成实测数据。
- 结论精度不得超过证据精度。
