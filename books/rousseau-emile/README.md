# 卢梭《爱弥儿》Skill 项目

## 项目说明
本项目基于用户上传的 EPUB《让-雅克·卢梭〈爱弥儿〉》，蒸馏原著教育哲学、发展观与社会化论述中的可迁移方法。项目区分原著解释、操作化推断和现代证据审查，不把十八世纪教育思想直接包装成当代实证指南。

## 底本
- 作者：Jean-Jacques Rousseau（让-雅克·卢梭）
- 书名：*Emile*
- 译者：Barbara Foxley
- 语言：英语
- 来源标识：Project Gutenberg eBook #5427
- EPUB 元数据日期：2004-04-01；文件修改时间：2026-11-03
- 原著章节：Author’s Preface；Books I–V；Book IV 内含 *The Creed of a Savoyard Priest*；Book V 后含 *Of Travel*
- Gutenberg 页面：https://www.gutenberg.org/ebooks/5427

## 项目结构
- [整体理论框架](FRAMEWORK.md)
- [原书结构与版本说明](BOOKS.md)
- [18 个原著 Skill 索引](SKILL-INDEX.md)
- [5 个跨书目 Skill](cross-book/)
- [来源与质量审计](audits/source-and-quality-audit.md)

## 方法原则
1. 原著论证、转述与现代操作化严格分层。
2. 每个 Skill 保留卷次锚点、触发场景、执行步骤和边界。
3. 不将卢梭的理想化导师—学生关系直接等同现代促进式教育。
4. 第五卷女性教育论述必须接受性别平等与主体权利审查。
5. 任何当代实践建议均须独立接受现代发展心理学、教育科学和儿童权利框架检验。

## 跨库调用
教育方法可与 [仓颉教育学 Skill 库](https://github.com/xiangwujx/cangjie-edu-skills) 中的布鲁纳、雅斯贝尔斯、怀特海、罗杰斯等方法交叉调用；心理学问题可参考 [仓颉心理学 Skill 库](https://github.com/xiangwujx/cangjie-psych-skills) 中温尼科特、罗杰斯、斯金纳等相关方法。跨库调用只表示研究工具互补，不代表理论同一。

## 规模
- 原著方法论 Skill：19 张（`skills/cangjie-*/SKILL.md`）。
- 跨书目研究方向：5 张（`cross-book/cangjie-cross-book-*/SKILL.md`）。
- 合计 24 张。2026-12-24 由早期扁平 `.md` 卡迁移为 `SKILL.md` 目录格式（补 frontmatter、R/I/A1/A2/E/B 分区、related_skills 与审计信息）。
