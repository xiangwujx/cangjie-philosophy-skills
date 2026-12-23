# 密尔《功利主义》Skill 项目

## 项目说明
本项目以用户上传的 EPUB 为底本，提炼约翰·斯图尔特·密尔《功利主义》的伦理学论证结构与可迁移分析方法。项目将原著解释、方法论操作化和跨书目比较分层处理。

## 底本
- 作者：John Stuart Mill（约翰·斯图尔特·密尔）
- 书名：*Utilitarianism*
- 文本版本：1879 年伦敦 Longmans, Green, and Co. 第七版重印本
- 书内说明：Reprinted from *Fraser's Magazine*
- Project Gutenberg：eBook #11224
- 首次电子发布：2004-02-01；EPUB 元数据更新：2026-11-05
- 语言：英语；本 EPUB 未提供中文译者信息，不能据此认定为某一中文译本。
- 原文入口：https://www.gutenberg.org/ebooks/11224

## 项目结构
- [整体理论框架](FRAMEWORK.md)
- [原书结构与版本说明](BOOKS.md)
- [23 个 Skill 索引](SKILL-INDEX.md)
- [跨书目比较 Skill](cross-book/)
- [来源与质量审计](audits/source-and-quality-audit.md)

## 方法原则
1. 以五章结构为依据，保留密尔的论证顺序。
2. 区分终极道德标准、次级规则、行动动机和道德制裁。
3. 区分快乐的质与量，不将功利主义缩减为即时快感计算。
4. 对“实际欲求证明可欲性”的论证保留逻辑审查，不把争议性推论当作定理。
5. 将正义、权利、安全和效用的关系作为全书核心难题处理。
6. 跨书目比较保留康德、边沁、亚里士多德、休谟、卢梭及现代权利理论的差异。

## 跨库方法设计
本轮方法结构参考教育库的“少而透”和“精神助产”，以及心理库的“促进者站位”和“可教性悖论审计”：强调聚焦核心论证、通过追问暴露隐含前提、区分内容讲授与理解生成、为每个结论设置反例审查。上述 Skill 仅作为方法设计参考，不归入密尔思想。

## 规模
- 原著方法论 Skill：17 张（`skills/cangjie-*/SKILL.md`）。
- 跨书目研究方向：6 张（`cross-book/cangjie-cross-book-*/SKILL.md`）。
- 合计 23 张。2026-12-24 由早期扁平 `.md` 卡迁移为 `SKILL.md` 目录格式（补 frontmatter、R/I/A1/A2/E/B 分区、related_skills 与审计信息）。
