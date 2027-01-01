# P134《简明逻辑学》原著来源、版本谱系与访问记录

## 1. 作品身份与中文书名

- 作者：Graham Priest（格雷厄姆·普里斯特）。
- 英文原名：Logic: A Very Short Introduction。
- 出版社：Oxford University Press，Very Short Introductions系列。
- 原版首版：2000年。
- 2013年中文译本正式书名为《简明逻辑学》，译者史正永、韩守利，译林出版社，ISBN 978-7-5447-2983-3。
- 书目CIP数据明确写明原书名Logic: A Very Short Introduction，版权年份2000。
- 2013年中文书目：https://read.douban.com/ebook/2513341/
- 2013年馆藏记录：https://opac.sdx.sh.cn/ILASOPAC/NTRdrBookRetr.do?LeftSubjectKey=%E9%80%BB%E8%BE%91%E5%AD%A6&LeftSubjectType=subject&LeftTypeKey=0&PageNum=10&SearchKey=%E8%91%97%EF%BC%9B&SearchType=text&leftLibnameKey=SDXLIB&leftLibnameType=libname&leftTypeType=type&nCurrentpage=5&searchWay=searchWayPrv

本项目书单题名“《逻辑学简史》”不是该书正式中文出版名。为避免张冠李戴，Skill的source_book及仓库索引统一改为《简明逻辑学》；目录路径保持不变，以免破坏现有引用。

## 2. 版本边界

### 2.1 2000年第一版

- 2013年中文译本对应2000年原版体系。
- 现有12张Skill的章节锚点主要落在第一版的有效性、真值函数、自指、条件句、模糊性、概率、逆概率、决策理论及简短逻辑史等内容。
- 该中文译本不应被标作2017年第二版译本。

### 2.2 2017年第二版

- Graham Priest, Logic: A Very Short Introduction, 2nd edition, Oxford University Press, published 26 October 2017.
- ISBN：9780198811701；Online ISBN：9780191848513。
- OUP明确说明第二版扩展了算法、公理及数学证明的讨论。
- 第二版目录包含15章；第14章“Halt! What goes there?”及第15章“Maybe it is true—but you can't prove it!”等内容不能反向说成2013年中文第一版已有。
- OUP书目与简介：https://academic.oup.com/book/684
- OUP章节目录：https://www.oupjapan.co.jp/en/products/detail/20082

## 3. 可核实的章节目录

OUP第二版目录列出以下主题；其中前13章与现有Skill主题的映射可用于辅助定位，但不代表2013年中译本逐章逐字相同：

1. Validity: What follows from what?
2. Truth Functions: or not?
3. Names and Quantifiers: is Nothing Something?
4. Descriptions and Existence: did the Greeks worship Zeus?
5. Self-reference: What is this Chapter About?
6. Necessity and Possibility: what will be must be?
7. Conditionals: what's in an if?
8. The Future and the Past: is Time Real?
9. Identity and Change: is Anything ever the Same?
10. Vagueness: how do you stop sliding down a slippery slope?
11. Probability: the strange case of the missing reference class
12. Inverse Probability: you can't be indifferent about it!
13. Decision Theory: great expectations
14. Halt! What goes there?
15. Maybe it is true—but you can't prove it!

全书另有“A Little History and Some Further Reading”及术语表、习题、解答和参考书目。故历史Skill应定位于简短历史回顾，而不能把本书误称为一部逻辑学通史。

## 4. 12张Skill的原著映射与来源层级

| Skill | 原著章节 | 作者文本资源与项目工具边界 |
|---|---|---|
| argument-form-first | Ch.1 Validity | 有效性关注推理形式；将争论拆成双方前提与结论是项目级论证整理工具 |
| validity-vs-truth | Ch.1 Validity; Ch.2 Truth Functions | 区分有效性与前提真值；两轴审查是项目级工具 |
| counterexample-method | Ch.1 Validity; Ch.2 Truth Functions | 反例可显示形式无效；将一般说法改写并复检是项目级训练 |
| paradox-recheck | Ch.5 Self-reference | 自指与悖论为作者讨论对象；“规则套回自身并修改制度模型”是项目级迁移 |
| explosion-principle | Ch.5 Self-reference; paraconsistent logic discussion | 经典逻辑的爆炸原则与弗协调逻辑对爆炸原则的拒绝须区分；默认“发现矛盾就修掉”会误读作者立场 |
| dialetheism-limit | Ch.5 Self-reference; dialetheism | 真矛盾论主张某些矛盾既真又假，不等于所有矛盾都可接受；“张力/真矛盾”分类是项目级辨析 |
| conditional-trap | Ch.7 Conditionals | 需区分物质条件句真值函数与自然语言条件句；条件句反例检验是项目级应用 |
| fuzzy-boundary | Ch.10 Vagueness | 模糊性与连锁悖论是作者讨论对象；分档和边界规则是行政/管理项目工具，不等同模糊逻辑本身 |
| probability-reasoning | Ch.11 Probability; Ch.12 Inverse Probability | 参照类、基准率与新证据是相关问题；三问流程是项目级贝叶斯推理工具 |
| decision-under-uncertainty | Ch.13 Decision Theory | 决策理论涉及不确定条件下的选择；“期望值＋最坏情形”双栏是项目级决策工具，不是作者唯一规定 |
| symbols-as-instruments | Preface to First Edition; whole-book presentation | 作者以非技术语言向普通读者解释逻辑；公式与日常话双向翻译是项目级教学/沟通工具 |
| history-of-logic-check | A Little History and Some Further Reading | 书末简短历史回顾可用于纠正“逻辑自古不变”的说法；本书不是全面逻辑史著作 |

## 5. 关键逻辑边界

### 5.1 有效性、可靠性与真值

- 有效性：若前提全真，则结论不可能为假。
- 可靠性（soundness）：推理有效且所有前提确实为真。
- 有效推理不保证前提为真；结论事实上为真也不保证推理形式有效。

### 5.2 爆炸原则与弗协调逻辑

- 经典逻辑中，若同时接受A与非A，可由爆炸原则推出任意命题。
- 弗协调逻辑旨在阻断从矛盾到任意结论的爆炸推理。
- 真矛盾论（dialetheism）主张某些矛盾确实既真又假；这与“任何矛盾都无害”或“所有冲突都是真矛盾”完全不同。
- 实务材料中发现矛盾时，先检查语境、时间、口径、来源和对象是否相同；不能不加判断地一律修正，也不能以真矛盾论为混乱辩护。

### 5.3 模糊性

- 模糊性讨论涉及边界个案与Sorites悖论。
- 分档、设阈值和制定边界规则属于现实决策中的项目级处理方式；它们不等于模糊逻辑的完整理论，也不自动解决语义模糊性。

### 5.4 概率与决策

- “基准率—新证据—参照类”是将概率章节转成可操作检查的项目工具；条件独立性必须由具体模型证明，不能当作默认前提。
- 期望值和最坏情形是决策分析的两个视角；效用、风险承受能力、概率估计质量和退出条件仍需分别说明。

## 6. 源稿缺口与访问限制

- 仓库中各Skill所称的中文解析稿《格雷厄姆·普里斯特〈逻辑学简史〉J.md》本轮未在P134目录或Library标题检索中找到。
- OUP提供书目、章节目录和第二版简介；2013年中文书目可确认其原名、译者、出版社、ISBN和2000年版权年份。
- 当前未取得2000年英文原著或2013年中文译本的完整合法数字正文；本轮不声称完成全文逐章核验。章节映射以正式目录和出版资料为依据，理论细节须保留相应证据边界。
- 本轮未将原著文件保存至用户Windows目录D:/Users/原著，不声称已完成本地归档。
- 获取日期：2027-01-01。
