# -*- coding: utf-8 -*-
"""迁移后收尾：校验 + 重建 SKILL-INDEX + README 规模段"""
import os, re, glob

ROOT = r"C:\cj\phil\books"
META = {
 "bury-history-of-freedom-of-thought": "J. B. 伯里《思想自由史》",
 "freud-general-introduction-to-psychoanalysis": "西格蒙德·弗洛伊德《精神分析概论》",
 "hegel-logic": "格奥尔格·威廉·弗里德里希·黑格尔《逻辑学》",
 "hegel-phenomenology-of-spirit": "格奥尔格·威廉·弗里德里希·黑格尔《精神现象学》",
 "hegel-philosophy-of-mind": "格奥尔格·威廉·弗里德里希·黑格尔《精神哲学》",
 "kant-critique-of-pure-reason": "伊曼努尔·康德《纯粹理性批判》",
 "locke-second-treatise": "约翰·洛克《政府论》下篇",
 "locke-some-thoughts-concerning-education": "约翰·洛克《教育漫谈》",
 "mill-on-liberty": "约翰·斯图亚特·密尔《论自由》",
 "mill-principles-of-political-economy": "约翰·斯图亚特·密尔《政治经济学原理》",
 "mill-system-of-logic": "约翰·斯图亚特·密尔《逻辑学体系：演绎与归纳》",
 "mill-utilitarianism": "约翰·斯图亚特·密尔《功利主义》",
 "mozi": "《墨子》",
 "robertson-short-history-freethought": "J. M. 罗伯逊《古今自由思想简史》",
 "rousseau-emile": "让-雅克·卢梭《爱弥儿》",
 "us-constitution-analysis-interpretation": "《美利坚合众国宪法：分析与解释》",
}

def cards(d):
    out = []
    for f in glob.glob(os.path.join(d, "*", "SKILL.md")):
        t = open(f, encoding="utf-8").read()
        name = re.search(r"^name: (.+)$", t, re.M).group(1).strip()
        title = re.search(r"^# (.+)$", t, re.M).group(1).strip()
        out.append((name, title, f))
    return sorted(out, key=lambda x: x[0])

def main():
    rows = []
    for book, title in META.items():
        base = os.path.join(ROOT, book)
        sk = cards(os.path.join(base, "skills"))
        cb = cards(os.path.join(base, "cross-book")) if os.path.isdir(os.path.join(base, "cross-book")) else []
        # 校验
        names = {n for n, _, _ in sk + cb}
        bad_rel, bad_fm = [], []
        for n, _, f in sk + cb:
            t = open(f, encoding="utf-8").read()
            for k in ("name:", "description:", "source_book:", "tags:", "related_skills:"):
                if not re.search(r"^" + re.escape(k), t, re.M):
                    bad_fm.append((n, k))
            m = re.search(r"^related_skills: \[(.*)\]$", t, re.M)
            if m:
                for x in [y.strip() for y in m.group(1).split(",") if y.strip()]:
                    if x not in names:
                        bad_rel.append((n, x))
            # 描述小瑕疵修正
            fixed = t.replace("。时使用：", "时使用：")
            if fixed != t:
                open(f, "w", encoding="utf-8", newline="\n").write(fixed)
        leftovers = glob.glob(os.path.join(base, "skills", "*.md")) + glob.glob(os.path.join(base, "cross-book", "*.md"))
        # SKILL-INDEX
        lines = [f"# {title} Skill 索引", "",
                 f"底本与版本边界见 [README.md](README.md) 与 [BOOKS.md](BOOKS.md)。", "",
                 f"## 原著方法论 Skill（{len(sk)}）", ""]
        for i, (n, t, f) in enumerate(sk, 1):
            lines.append(f"{i}. [{t}](skills/{n}/SKILL.md)")
        if cb:
            lines += ["", f"## 跨书目研究方向（{len(cb)}）", ""]
            for i, (n, t, f) in enumerate(cb, 1):
                lines.append(f"{i}. [{t}](cross-book/{n}/SKILL.md)")
        lines += ["", f"原著 Skill {len(sk)} 个；跨书目 {len(cb)} 个。2026-12-24 由早期扁平卡迁移为 SKILL.md 目录格式。", ""]
        open(os.path.join(base, "SKILL-INDEX.md"), "w", encoding="utf-8", newline="\n").write("\n".join(lines))
        # README 规模段
        rp = os.path.join(base, "README.md")
        rt = open(rp, encoding="utf-8").read() if os.path.exists(rp) else f"# {title}\n"
        if "## 规模" not in rt:
            seg = (f"\n## 规模\n- 原著方法论 Skill：{len(sk)} 张（`skills/cangjie-*/SKILL.md`）。\n"
                   + (f"- 跨书目研究方向：{len(cb)} 张（`cross-book/cangjie-cross-book-*/SKILL.md`）。\n" if cb else "")
                   + f"- 合计 {len(sk)+len(cb)} 张。2026-12-24 由早期扁平 `.md` 卡迁移为 `SKILL.md` 目录格式（补 frontmatter、R/I/A1/A2/E/B 分区、related_skills 与审计信息）。\n")
            rt = rt.rstrip() + "\n" + seg
            open(rp, "w", encoding="utf-8", newline="\n").write(rt)
        rows.append((book, len(sk), len(cb), len(leftovers), bad_fm[:3], bad_rel[:3]))
    for r in rows:
        print(f"{r[0]}\tskills={r[1]}\tcross={r[2]}\tleftover={r[3]}\tbadfm={r[4]}\tbadrel={r[5]}")

main()
