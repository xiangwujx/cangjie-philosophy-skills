# P094《查拉图斯特拉如是说》原著核验与Skill审计

**核验日期：2026-12-31**  
**核验目标：** 核对四部作品的初版出版顺序、原文节名和12项Skill的方法归属、执行边界与叙事解释。

## 1. 作品身份与四部出版史

目标作品：Friedrich Nietzsche, *Also sprach Zarathustra. Ein Buch für Alle und Keinen.*

| 部分 | 初次出版 | 出版地与出版社 | 文本状态 |
|---|---|---|---|
| 第一部 | 1883 | Chemnitz, Verlag von Ernst Schmeitzner | 独立初版 |
| 第二部 | 1883 | Chemnitz, Verlag von Ernst Schmeitzner | 独立初版 |
| 第三部 | 1884 | Chemnitz, Verlag von Ernst Schmeitzner | 独立初版 |
| 第四部 | 1885 | Leipzig, E. W. Fritzsch | 私人印行，非一般公开发行 |

前三部于1886年曾以三部合订形式再版；这不是四部完整本。第四部1885年以私人印本方式印行，印数常见记载为40册，个别书目记为45册；它于1891年首次公开印行，1892年才出现四部合订的完整公开版本。**不能把1886年三部本或1892年四部合订本当成四部作品的最初出版版本，也不能把第四部的私人印行与公开发行混为一谈。**

## 2. 原文底本与版本边界

本轮使用Nietzsche Source的数字批判版eKGWB作为四部原文定位和文本核对入口。各部页面保留了初版题名页、出版地、出版社和年份信息：

- 第一部（1883）：https://www.nietzschesource.org/eKGWB/Za-I
- 第二部（1883）：https://www.nietzschesource.org/eKGWB/Za-II
- 第三部（1884）：https://www.nietzschesource.org/eKGWB/Za-III
- 第四部（1885私印）：https://www.nietzschesource.org/eKGWB/Za-IV

eKGWB是数字批判版文本，不等同于逐页扫描影像；本轮利用其校勘文本和各部出版信息核对原文节名及关键段落。未声称对四部实体初版逐页进行全部异文校勘。

出版史交叉来源：
- Graham Parkes, “Introduction to Nietzsche’s Thus Spoke Zarathustra”（说明1886年三部本及1885年第四部私印）：https://www.grahamparkes.net/wp-content/uploads/2023/04/N21-Parkes-Introduction_to_Nietzsches_ThusSpoke_Zarathustra.pdf#page=20
- 第四部1891年首次公开印行及1885年私人印本印数记录（不同目录对40/45册有差异）：https://www.ketterer-rarebooks.de/result.php?anr=526&limit_von_details=1&objsei=1&shw=1&verfasserform=Nietzsche%2C+Friedrich
- 1892年四部完整本及前三部1883/1884、第四部1885的出版信息：https://content.penguinrandomhouse.de/content/edition/excerpts_extended/Leseprobe_978-3-938484-21-0.pdf#page=4

## 3. 关键原文锚点

| 原文锚点 | 主题 | 相关Skill |
|---|---|---|
| 第一部《查拉图斯特拉序言》§§1–10 | 先知角色、群众、门徒、超人与末人、桥梁/绳索意象 | voice-attribution；identity-as-transition；type-not-caste |
| 第一部《三种变形》 | 骆驼、狮子、孩子；承担、否定、创造 | camel-lion-child-audit；symbol-as-relation |
| 第一部《重力之灵》 | 重力、负担和价值压力的意象关系 | symbol-as-relation |
| 第一部《赠予的德性》§3 | 教师要求弟子离开、反对和寻找自己；“永远只做学生”是对老师的坏报答 | gift-not-hoard；teacher-irony-audit |
| 第四部《蜂蜜祭》 | 查拉图斯特拉的赠予/献出意象，作为赠予主题的叙事补充 | gift-not-hoard |
| 第一部《千个目标》 | 价值设定及其历史性 | four-track-audit；type-not-caste |
| 第二部《蜘蛛》 | 怨恨、平等话语和复仇心理 | double-check-autonomy；four-track-audit |
| 第二部《自我克服》 | 价值创造、生命的服从与自我克服 | double-check-autonomy；four-track-audit |
| 第二部《从救赎》 | 意志无法向后意愿；对“它曾经如此”的反抗 | past-three-sentences |
| 第三部《幻象与谜》 | 门户、瞬间、过去与未来的关系 | symbol-as-relation |
| 第四部《高人》 | 高人群像、追随、崇拜和不完整的超越 | teacher-irony-audit；voice-attribution；type-not-caste |
| 第四部《驴节》 | 高人重新寻求崇拜对象的戏仿场景 | style-parody-detection；teacher-irony-audit |
| 第四部《夜游者之歌》 | 午夜之歌、永恒轮回的肯定 | open-ending-reading |
| 第四部《征兆》 | 狮子、鸽子、“我的孩子们近了”、查拉图斯特拉离开洞穴 | open-ending-reading；symbol-as-relation |

关键原文核对：
- “人报答老师最坏的方式，就是永远只做学生”出现在第一部《赠予的德性》第3节，随后查拉图斯特拉劝弟子离开他、反对他并寻找自己。
- 第二部《从救赎》讨论意志对过去的反抗与复仇；三句式复盘不是原文方法。
- 第四部《征兆》以“我的孩子们近了”及查拉图斯特拉离开洞穴收束；这证明文本具有面向未来的开放效果，但不能单凭此推断作者有意设计了一个完整的“开放结尾”。
- 第四部《驴节》是仪式戏仿的明确案例；不能据此把全书所有庄严语调或宗教意象都判为反讽。

## 4. 十二项Skill的归属总判断

12项Skill全部是项目级文本分析、教育迁移、反思、伦理审查或叙事阅读工具。没有一项可以标记为尼采在《查拉图斯特拉如是说》中明确提出的可执行流程。

特别说明：
- D/P/N/S四轨是项目建立的分析框架，不是尼采自己的四分法。
- “三句复盘”是对第二部《从救赎》的项目级反思迁移，不是心理治疗，也不是原文流程。
- “双检自主”是尼采与康德的跨作者综合；康德普遍法则/人性公式与尼采自我克服具有不同规范基础，不得伪装为理论等同。
- “开放结尾”只描述第四部的文本效果；第四部1885年私印、1891年公开印行、1892年合订出版的过程，要求对作者意图保持审慎。
- “骆驼—狮子—孩子”是寓言性精神变形，不是年龄阶段、人格等级或普遍发展量表。
- “末人/超人”是文本中的价值性形象，不能直接用来给现实人群贴标签；同时也不能抹去尼采原文中的价值等级和精英主义风险。

## 5. 旧解析稿与证据边界

资料库检索未找到旧解析稿“弗里德里希·尼采《查拉图斯特拉如是说》Y.md”。旧Skill原先使用解析稿内部编号作为章节锚点；本轮已改为四部原文的实际篇名和出版层次，不再把旧解析稿编号当作原著节号。

## 6. 十二项Skill结构与内容验收

- 12项均有必需Frontmatter字段：name、description、source_book、source_chapter、method_origin、evidence_level、text_layer、related_skills。
- 12项均具备R/I/A1/A2/E/B六部分。
- 内部related_skills引用无重复、无断链。
- 12项均标记为项目级工具；跨作者综合、心理反思提示和教学迁移均已明确标注。
- 已修正的关键边界：不把人物台词自动归为作者命题；不把象征当固定密码；不把寓言当普遍人格量表；不把反讽泛化为全书唯一语调；不把未完成或私印出版史误写为作者意图。

**P094按四部可访问原文、初版出版信息和12项Skill覆盖范围结案。** 未声称完成全部实体初版逐页校勘，也未把项目级工具归为尼采本人明示的方法。
