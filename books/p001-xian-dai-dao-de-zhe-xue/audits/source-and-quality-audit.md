# p001《现代道德哲学》来源与质量审计

## 一、审计范围与底本

- 书目：G. E. M. Anscombe, “Modern Moral Philosophy,” *Philosophy*, Vol. 33, No. 124 (January 1958), pp. 1–19. DOI: 10.1017/S0031819100037943.
- 原刊来源：Cambridge University Press 原刊 PDF，https://www.cambridge.org/core/services/aop-cambridge-core/content/view/9E56836F22C34BE2CE4A3E763691C2FB/S0031819100037943a.pdf
- 书目与页码：出版社卷期页确认 1958 年 1 月、33 卷 124 期、1–19 页。
- 当前仓库状态：目录内有 README、SKILL-INDEX 和 7 张 Skill；未发现原始解析稿“G.E.M.安斯康姆《现代道德哲学》LY.md”，也未发现本书此前的 source-and-quality-audit.md。现有 Skill 的原文资源段多以该解析稿为锚点，不能将其误写成安斯康姆原文。
- 本轮取得了出版社托管的英文原刊全文，可直接核验原著命题与页码。此项核验不等于取得原项目解析稿。

## 二、总体验收判断

**状态：主要整改已写回，待最终复核后结案。**

七张 Skill 均有触发场景、执行步骤和边界，具备基本可执行性；主要风险在来源层级与概念适用范围。尤其需要区分：
1. 原著明说的哲学论点；
2. 原著历史论证的分析性重构；
3. 蒸馏者设计的现代操作流程；
4. 原著发表后的学术史评价。

不得把第 2—4 类内容伪装成作者原法。

## 三、逐卡审查

### 1. obligation-genealogy-audit

- 原著依据：pp. 5–8。作者追溯特殊道德意义的“ought”、moral obligation 与 duty，指出其与基督教法概念伦理观的历史联系；当该思想框架被放弃后，相关概念可能作为失去根基的遗存继续存在。
- 问题：现卡把对象扩展为法规、宗教、职业伦理、习俗、家规等一切规范框架，并用“有制裁、有共同体承认”判断框架是否在场。这是现代制度分析的扩展，不是原著论证本身。原著特别区分普通 should/ought/needs 与特殊道德意义的 ought（pp. 4–8、17–18）。
- 整改：把触发范围限定为特殊道德义务话语；保留一般制度义务作为迁移应用，但单独标注。不得以“框架失效”直接推出某项具体义务不正当。

### 2. institution-vs-life-boundary

- 原著依据：作者批判特定历史形成的 law conception of ethics，并明确伦理研究与人的行动、德性和正义问题仍然存在（pp. 5–8、14–19）。
- 判断：区分“批判道德建制”与“否定伦理生活”是有用的分析性重构，但“建制层／生活层”不是作者在本文中正式提出的二分术语。
- 整改：在 R 段和使用纪律中明确标记为蒸馏者重构；不要把“伦理生活”当作原著术语。

### 3. should-talk-source-check

- 原著依据：pp. 4–8、12–14、17–18。作者讨论普通 ought 与具有特殊强制意味的 moral ought，并分析法律、契约及社会规范作为替代性 law conception 的可能性。
- 判断：现卡已标明这是“迁移建议”，来源归属方向正确。
- 整改：触发条件必须限定为特殊道德义务／道德 ought 的正当性争议；普通技术性 should、needs 或明确法律指令不应自动触发本流程。

### 4. virtue-turn-decision

- 原著依据：pp. 14–18。作者认为未来可以在厘清 action、intention、pleasure、wanting 等心理学概念后，再开始研究 virtue；同时指出 human nature、human action、virtue 与 flourishing 的理论基础仍有重大缺口。
- 问题：原著没有提出组织管理意义上的“义务转德性决策”，也没有提出“条款与品质双轨安排”。当前卡片将蒸馏者应用方案写得过于接近作者的终极命题。
- 整改：将“是否转向德性”降格为当代应用问题；明确双轨安排是蒸馏者设计，不能归于安斯康姆；不得把作者的研究议程改写成已完成的德性伦理制度方案。

### 5. genealogy-position-map

- 原著依据：本文直接讨论 Aristotle、Butler、Hume、Kant、Bentham、Mill、Moore、Sidgwick 等思想家（pp. 1–3、8–14）。
- 问题：五槽定位表是蒸馏者工具；“接续者”“向后发展”“德性伦理学复兴”等内容属于后续思想史判断，不能仅凭本文作证。现卡列入 Nietzsche、Wittgenstein、Williams 等谱系位置时，须分别提供独立文献来源。
- 整改：明确五槽表为蒸馏者构建；每个谱系槽必须有独立可核出处；没有出处时标“未核”，不将后来的影响史写成作者自我定位。

### 6. anscombe-thesis-hold

- 原著依据：本文未定义一个名为“Anscombe thesis”的单一正式命题。
- 判断：悬置未知命题、禁止代填的认识论纪律有效，但当前名称可能使人误以为该术语由原著正式提出。
- 整改：改为一般性的“未展开命题悬置处置”；保留“Anscombe 命题”作为某一解析稿中的待核标签时，须标明其来源是解析稿而非原著。

### 7. no-quote-no-claim

- 判断：证据分级与不伪造引文的规则有效。
- 整改：现已取得出版社托管的英文原刊全文，本书不再适用“没有原文可核”的旧证据状态。卡片应保留为通用条件性方法，并将本书实例改为：可核原文可逐字引用并标页码；无法核验的二手转述仍不得加引号。

## 四、原著核心命题校准

1. 作者提出三项主张：暂缓当前形态的道德哲学；若心理上可行，应放弃特殊道德意义的 obligation、duty、morally right/wrong 与 moral ought；从 Sidgwick 以来英美道德哲学家之间的差异不如其共同问题重要（p. 1）。
2. 普通 should、ought、needs、must 并未被要求废弃；批判对象是这些词获得特殊道德强制意味后的用法（pp. 4–8、17–18）。
3. 作者的历史解释涉及基督教的 law conception of ethics，以及义务、受约束、许可和免责概念的历史沉积（pp. 5–6）。
4. 作者并未给出完整的德性伦理学理论。她指出需要先研究行动、意图、快乐、欲望，并承认人性、德性与 flourishing 的理论基础尚未建立（pp. 14–18）。
5. 作者讨论契约与社会规范作为替代 law conception 的可能性，并指出以人类德性作为“规范”时，概念已不再等同于法律（pp. 12–14）。

## 五、验收与结案条件

- 七张 Skill 的 R 段均明确区分原著、转述、重构与现代应用。
- obligation / moral ought 与普通 ought 的范围边界已修正。
- 德性转向卡不再把现代组织设计归为作者方案。
- 思想谱系卡的后续影响判断具备独立来源。
- “Anscombe thesis”不再被表述为原著正式术语。
- 本书索引、七张卡、来源审计报告的数量与关系字段复核通过。

完成以上整改后，再进行一次七卡回读和书内关联闭合检查；通过后方可结案并进入 p002。

## 六、参考来源

- Anscombe, G. E. M. (1958). “Modern Moral Philosophy.” *Philosophy*, 33(124), 1–19. DOI: 10.1017/S0031819100037943. Cambridge University Press 原刊 PDF：上述链接。
- Cambridge Core 卷期目录：https://www.cambridge.org/core/journals/philosophy/issue/0A7B519EFFA4F12ADF90002410A24014


## 七、本轮整改写回记录（2026-12-30）

- 已修订 7/7 张 Skill 的原著来源定位与适用边界。
- 将 source_chapter 从原项目解析稿内部节号改为 1958 年原刊页码及具体议题范围。
- obligation-genealogy-audit：收紧到特殊道德意义的 obligation / duty / moral ought，区分普通 ought 与现代制度迁移。
- institution-vs-life-boundary：明确“建制层／生活层”为分析性重构，不冒充作者正式术语。
- should-talk-source-check：将三问流程明确标为蒸馏者的现代迁移，并限制触发范围。
- virtue-turn-decision：将规则与德性双轨设计明确标为现代应用，不归于作者原法。
- genealogy-position-map：将五槽谱系图标为蒸馏者工具，要求后续影响判断另有独立来源。
- anscombe-thesis-hold：明确本文未定义正式的“Anscombe thesis”，改作通用命题悬置方法。
- no-quote-no-claim：更新原刊全文已可取得的证据状态，保留无原文时的通用引文纪律。
- 书目 README 已增加本审计报告入口。
- 结构回读：7/7 均具备 R/I/A1/A2/E/B 六段；执行步骤均不少于 6 步；书内 related_skills 目标全部存在，无自引用、无悬空目标。

## 八、仍需最终复核的事项

- 重新回读 7 张 Skill 的完整正文，确认本轮替换未留下旧的过度归属语句。
- 复核 p001 索引与 7 个文件的 slug、数量一致。
- 原项目解析稿“LY.md”未包含在当前 p001 目录中；凡引用该解析稿的历史记录，均只能视为仓库内既有声明，不能声称本轮独立核验。
- 哲学库全库 README 与递归文件树存在 85 张 Skill 数量差异；这是全库级问题，单本结案不代表该差异已解决。
