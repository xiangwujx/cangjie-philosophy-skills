# -*- coding: utf-8 -*-
"""更新根 README 规模总表中 16 册的卡片数量"""
import re

P = r"C:\cj\phil\README.md"
COUNTS = {
 "bury-history-of-freedom-of-thought": "15 张",
 "freud-general-introduction-to-psychoanalysis": "13 张",
 "hegel-logic": "23 张（含跨书 5）",
 "hegel-phenomenology-of-spirit": "26 张（含跨书 6）",
 "hegel-philosophy-of-mind": "25 张（含跨书 5）",
 "kant-critique-of-pure-reason": "26 张（含跨书 6）",
 "locke-second-treatise": "21 张（含跨书 5）",
 "locke-some-thoughts-concerning-education": "24 张（含跨书 6）",
 "mill-on-liberty": "24 张（含跨书 6）",
 "mill-principles-of-political-economy": "26 张（含跨书 6）",
 "mill-system-of-logic": "30 张（含跨书 6）",
 "mill-utilitarianism": "23 张（含跨书 6）",
 "mozi": "16 张",
 "robertson-short-history-freethought": "16 张",
 "rousseau-emile": "24 张（含跨书 5）",
 "us-constitution-analysis-interpretation": "15 张",
}

t = open(P, encoding="utf-8").read()
changed = 0
for d, cnt in COUNTS.items():
    pat = re.compile(r"^(\| \d+ \| .+? \| )(仅提纲)( \| `books/" + re.escape(d) + r"/` \|)$", re.M)
    t2, n = pat.subn(lambda m: m.group(1) + cnt + m.group(3), t)
    if n:
        changed += n
        t = t2
open(P, "w", encoding="utf-8", newline="\n").write(t)
print("rows updated:", changed)
left = re.findall(r"^\| \d+ \| .+? \| 仅提纲 \| `books/([^/]+)/`", t, re.M)
print("still 仅提纲:", left)
