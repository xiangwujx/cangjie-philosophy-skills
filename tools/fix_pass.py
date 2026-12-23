# -*- coding: utf-8 -*-
"""描述与标点小修：问句触发改写、重复句号合并"""
import os, re, glob

BOOKS = """bury-history-of-freedom-of-thought freud-general-introduction-to-psychoanalysis hegel-logic
hegel-phenomenology-of-spirit hegel-philosophy-of-mind kant-critique-of-pure-reason locke-second-treatise
locke-some-thoughts-concerning-education mill-on-liberty mill-principles-of-political-economy mill-system-of-logic
mill-utilitarianism mozi robertson-short-history-freethought rousseau-emile
us-constitution-analysis-interpretation""".split()

def fix(t):
    t = t.replace("。。", "。").replace("，，", "，").replace("；；", "；")
    t = t.replace("。适用于", "。适用于")
    def q(m):
        return f"  处理「{m.group(1)}」这类问题时使用："
    t = re.sub(r"  当([^\n]+?？)时使用：", q, t)
    t = re.sub(r"  当([^\n]+?。)时使用：", lambda m: f"  当{m.group(1)[:-1]}时使用：", t)
    return t

n = 0
for b in BOOKS:
    for f in glob.glob(os.path.join(r"C:\cj\phil\books", b, "**", "SKILL.md"), recursive=True):
        t = open(f, encoding="utf-8").read()
        t2 = fix(t)
        if t2 != t:
            open(f, "w", encoding="utf-8", newline="\n").write(t2)
            n += 1
print("fixed", n)
