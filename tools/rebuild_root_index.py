# -*- coding: utf-8 -*-
"""重建根 SKILL-INDEX：列出全部早期子库目录及其卡片数"""
import os, glob

ROOT = r"C:\cj\phil"
BOOKS = r"C:\cj\phil\books"
TITLES = {
 "hegel-philosophy-of-fine-art": "黑格尔《美术哲学》",
 "kant-critique-of-judgement": "康德《判断力批判》",
 "kant-critique-of-practical-reason": "康德《实践理性批判》",
 "kant-power-of-mind-dietetics": "康德《论心灵的力量》",
 "bury-history-of-freedom-of-thought": "J. B. 伯里《思想自由史》",
 "freud-general-introduction-to-psychoanalysis": "弗洛伊德《精神分析概论》",
 "hegel-logic": "黑格尔《逻辑学》",
 "hegel-phenomenology-of-spirit": "黑格尔《精神现象学》",
 "hegel-philosophy-of-mind": "黑格尔《精神哲学》",
 "kant-critique-of-pure-reason": "康德《纯粹理性批判》",
 "locke-second-treatise": "洛克《政府论》下篇",
 "locke-some-thoughts-concerning-education": "洛克《教育漫谈》",
 "mill-on-liberty": "密尔《论自由》",
 "mill-principles-of-political-economy": "密尔《政治经济学原理》",
 "mill-system-of-logic": "密尔《逻辑学体系：演绎与归纳》",
 "mill-utilitarianism": "密尔《功利主义》",
 "mozi": "《墨子》",
 "montesquieu-spirit-of-laws": "孟德斯鸠《论法的精神》",
 "robertson-short-history-freethought": "J. M. Robertson《古今自由思想简史》",
 "rousseau-emile": "卢梭《爱弥儿》",
 "rousseau-social-contract-discourses": "卢梭《社会契约论与论说》",
 "us-constitution-analysis-interpretation": "《美利坚合众国宪法：分析与解释》",
}

def count(d):
    n = len(glob.glob(os.path.join(d, "**", "SKILL.md"), recursive=True))
    return n

lines = ["# 仓颉哲学 Skill 总索引", "",
         "本文件列出早期独立子库目录（含编者子库与后续补卡册）。按字母顺序编册的 p001–p219 各册见 [README.md](README.md) 规模总表。", "",
         "## 子库一览", ""]
rows = []
for d, t in TITLES.items():
    p = os.path.join(BOOKS, d)
    if not os.path.isdir(p):
        continue
    n = count(p)
    rows.append((t, d, n))
for t, d, n in sorted(rows):
    lines.append(f"- **{t}**：{n} 张 → [书目索引](books/{d}/SKILL-INDEX.md)")
lines += ["", "## 使用说明",
          "按具体研究问题调用对应书目的原著 Skill；需要比较不同著作时，再调用相应跨书目 Skill。不可用跨书目概括替代原著的逐章论证。涉及健康与医学主题时，历史文本只作为思想史材料，不构成诊疗建议。", ""]
open(os.path.join(ROOT, "SKILL-INDEX.md"), "w", encoding="utf-8", newline="\n").write("\n".join(lines))
print("\n".join(lines[:6]))
print("dirs:", len(rows))
