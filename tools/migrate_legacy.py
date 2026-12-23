# -*- coding: utf-8 -*-
"""哲学卷老目录补卡：扁平 .md -> SKILL.md 目录格式（通用迁移器）
用法：python migrate_legacy.py <book-dir-name> [--dry]
不变式：正文原有文字尽量原样搬移，只做分节归一、frontmatter 规范化、related 互链与审计段补齐。
"""
import os, re, sys, glob, json

ROOT = r"C:\cj\phil\books"

META = {
 "bury-history-of-freedom-of-thought": dict(prefix="bury", book="J. B. 伯里《思想自由史》", slugbase=""),
 "freud-general-introduction-to-psychoanalysis": dict(prefix="freud", book="西格蒙德·弗洛伊德《精神分析概论》", slugbase=""),
 "hegel-logic": dict(prefix="hegel", book="格奥尔格·威廉·弗里德里希·黑格尔《逻辑学》", slugbase="logic"),
 "hegel-phenomenology-of-spirit": dict(prefix="hegel", book="格奥尔格·威廉·弗里德里希·黑格尔《精神现象学》", slugbase="phenomenology"),
 "hegel-philosophy-of-mind": dict(prefix="hegel", book="格奥尔格·威廉·弗里德里希·黑格尔《精神哲学》", slugbase="mind"),
 "kant-critique-of-pure-reason": dict(prefix="kant", book="伊曼努尔·康德《纯粹理性批判》", slugbase="pure-reason"),
 "locke-second-treatise": dict(prefix="locke", book="约翰·洛克《政府论》下篇", slugbase="second-treatise"),
 "locke-some-thoughts-concerning-education": dict(prefix="locke", book="约翰·洛克《教育漫谈》", slugbase="education"),
 "mill-on-liberty": dict(prefix="mill", book="约翰·斯图亚特·密尔《论自由》", slugbase="on-liberty"),
 "mill-principles-of-political-economy": dict(prefix="mill", book="约翰·斯图亚特·密尔《政治经济学原理》", slugbase="political-economy"),
 "mill-system-of-logic": dict(prefix="mill", book="约翰·斯图亚特·密尔《逻辑学体系：演绎与归纳》", slugbase="system-of-logic"),
 "mill-utilitarianism": dict(prefix="mill", book="约翰·斯图亚特·密尔《功利主义》", slugbase="utilitarianism"),
 "mozi": dict(prefix="mozi", book="《墨子》", slugbase=""),
 "robertson-short-history-freethought": dict(prefix="robertson", book="J. M. 罗伯逊《古今自由思想简史》", slugbase=""),
 "rousseau-emile": dict(prefix="rousseau", book="让-雅克·卢梭《爱弥儿》", slugbase="emile"),
 "us-constitution-analysis-interpretation": dict(prefix="constitution", book="《美利坚合众国宪法：分析与解释》", slugbase=""),
}

KEYMAP = [
 ("AUDIT", ["审计信息", "审计说明"]),
 ("REL",   ["相关 skills", "相关 Skills"]),
 ("QE",    ["质量检查", "审计提示"]),
 ("OUT",   ["输出要求", "预期产出", "完成标准"]),
 ("A1",    ["A1"]),
 ("A2",    ["A2"]),
 ("E",     ["E"]),
 ("B",     ["B"]),
 ("R",     ["R"]),
 ("I",     ["I"]),
 ("R_AUX", ["文本锚点", "原著锚点", "洛克文本锚点", "比较文本", "原书锚点"]),
 ("I2",    ["核心判断", "核心方法", "方法论骨架", "方法论结构", "方法原则", "可迁移方法", "比较维度", "方法论"]),
 ("A2",    ["触发场景", "应用/触发场景", "应用与触发场景", "研究触发", "研究任务"]),
 ("E",     ["执行步骤", "操作流程", "比较流程", "执行方法", "比较步骤", "研究步骤", "比较程序", "比较流程"]),
 ("B",     ["适用边界", "边界", "理论边界", "比较边界", "不可等同处", "边界与防误读", "现代 Skill 协作边界", "解释边界", "反向审查"]),
 ("A2",    ["研究问题", "比较问题"]),
 ("I2",    ["理论", "方法论", "比较维度"]),
 ("B",     ["研究边界"]),
]

def norm_head(h):
    h = h.strip()
    h = re.sub(r"^Skill\s*\d+\s*[：:]\s*", "", h)
    core = re.split(r"[｜|—（(]", h)[0].strip()
    core = re.sub(r"^\d+[\.、]\s*", "", core)
    return core, h

def classify(head):
    core, full = norm_head(head)
    for key, names in KEYMAP:
        for n in names:
            if core == n or full.startswith(n):
                return "I" if key == "I2" else key
    return None

def parse(text):
    fm = {}
    body = text
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            raw = parts[1]
            body = parts[2]
            cur = None
            for line in raw.splitlines():
                m = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
                if m:
                    cur = m.group(1)
                    val = m.group(2).strip()
                    fm[cur] = val if val and val != "|" else ""
                elif cur and line.strip():
                    fm[cur] = (fm.get(cur, "") + " " + line.strip()).strip()
    return fm, body

def sections(body):
    out = []
    cur, buf = "__lead__", []
    for line in body.splitlines():
        if line.startswith("## "):
            out.append((cur, "\n".join(buf).strip()))
            cur, buf = line[3:].strip(), []
        elif line.startswith("# "):
            continue
        else:
            buf.append(line)
    out.append((cur, "\n".join(buf).strip()))
    return out

def title_of(body, fm):
    m = re.search(r"^#\s+(.+)$", body, re.M)
    t = (m.group(1) if m else fm.get("title", "")) or ""
    t = re.sub(r"^Skill\s*\d+\s*[：:]\s*", "", t).strip()
    return t

def slug_of(fname, fm, meta):
    base = fm.get("name", "") or os.path.splitext(fname)[0]
    base = re.sub(r"^\d+[-_]", "", base)
    base = base.replace("cangjie-", "")
    for p in (meta["prefix"] + "-", "cross-book-"):
        while base.startswith(p):
            base = base[len(p):]
    base = re.sub(r"[^a-z0-9\-]+", "-", base.lower()).strip("-")
    return base

def squeeze(s, n=120):
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"^[\-\*\d\.\s]+", "", s)
    return s if len(s) <= n else s[:n].rstrip() + "…"

def build(fname, text, meta, kind):
    fm_in, body = parse(text)
    secs = sections(body)
    bucket = {"R": [], "R_AUX": [], "I": [], "A1": [], "A2": [], "E": [], "B": [],
              "OUT": [], "QE": [], "AUDIT": [], "REL": [], "OTHER": []}
    lead = ""
    for head, content in secs:
        if head == "__lead__":
            lead = content
            continue
        key = classify(head)
        if key is None:
            bucket["OTHER"].append((head, content))
        else:
            bucket[key].append((head, content))

    def flat(key):
        return "\n\n".join(c for _, c in bucket[key]).strip()

    title = title_of(body, fm_in) or slug_of(fname, fm_in, meta)
    slug = slug_of(fname, fm_in, meta)
    sb = meta.get("slugbase", "")
    tail = slug if (not sb or slug.startswith(sb)) else (sb + "-" + slug)
    name = ("cangjie-cross-book-" + meta["prefix"] + "-" + tail) if kind == "cross" else ("cangjie-" + meta["prefix"] + "-" + tail)

    r = flat("R")
    r_aux = flat("R_AUX")
    if r_aux:
        r = (r + "\n\n" if r else "") + r_aux
    i = flat("I")
    a1 = flat("A1")
    a2 = flat("A2")
    e = flat("E")
    b = flat("B")
    out = flat("OUT")
    qe = flat("QE")
    audit = flat("AUDIT")
    extras = bucket["OTHER"]

    if not a1:
        if r_aux:
            a1 = ("原卡未单列原著案例。原著位置：" + squeeze(r_aux, 160)
                  + "。具体例证须回原文补证，不得以本节替代原文。")
        else:
            a1 = "原卡未单列原著案例，须回原文补证（锚点见 R 段）。"
    if not a2:
        a2 = "需要就此主题作解释、比较或应用分析时调用。"
    if not out:
        out = "文本锚点、概念界定、论证步骤、边界与待核项。"
    if not qe:
        qe = "- 是否区分原著主张、结构重建与当代操作化？\n- 是否给出可核对的文本锚点？\n- 是否至少标出一处反例或限制条件？"
    if extras:
        r = r + "\n\n**补充材料（原卡其余分节，保留原文）**\n" + "\n\n".join(f"### {h}\n{c}" for h, c in extras)

    desc = fm_in.get("description", "").strip()
    desc = re.sub(r"\s+", " ", desc)
    if len(desc) < 30:
        trig = squeeze(a2, 80).strip("。；;，, 、")
        core = squeeze(i, 90)
        desc = f"当{trig}时使用：{core}适用于原著解释、理论比较与方法迁移；不适用于把本卡步骤冒充原著原文。英文触发：{slug.replace('-', ' ')}."

    chapter = fm_in.get("source_chapter") or fm_in.get("source_chapters") or fm_in.get("chapter") or ""
    chapter = chapter.strip("[]\" ") or "见本册 BOOKS.md 结构说明"
    tags = fm_in.get("tags", "").strip("[] ")
    if not tags:
        tags = meta["prefix"] + ", legacy-migrated"
    else:
        tags = ", ".join(x.strip().strip('"\'') for x in tags.split(","))

    src_book = meta["book"]

    return dict(name=name, slug=slug, title=title, desc=desc, book=src_book, chapter=chapter,
                tags=tags, r=r, i=i, a1=a1, a2=a2, e=e, b=b, out=out, qe=qe, audit=audit,
                old_rel=fm_in.get("related_skills", ""), kind=kind)

def render(c, rel, book):
    e = c["e"].strip()
    if e and not re.match(r"^\s*1[\.、]", e):
        e = "\n".join(f"{k+1}. {line.strip()}" for k, line in enumerate([x for x in e.splitlines() if x.strip()]))
    qe = "\n".join(x if x.startswith("-") else "- " + x for x in c["qe"].splitlines() if x.strip())
    audit_extra = ("\n" + c["audit"].strip()) if c["audit"].strip() else ""
    return f"""---
name: {c['name']}
description: |
  {c['desc']}
source_book: {c['book']}
source_chapter: {c['chapter']}
tags: [{c['tags']}, cangjie]
related_skills: [{', '.join(rel)}]
---

# {c['title']}

## R — 原文 / 原著方法论资源

{c['r']}

— 以上为底本卷章主题的中文转述或转述·推断，不是逐字引文；不得将当代操作步骤反向归为原著原文。

## I — 方法论骨架

{c['i']}

## A1 — 原著中的应用

{c['a1']}

## A2 — 触发场景

{c['a2']}

## E — 可执行步骤

{e}

**预期产出**：{c['out']}

**判停条件**：证据不足或文本层次不清时停在描述层，不下结论。

## B — 边界

{c['b']}

### 使用纪律

{qe}

## 相关 Skills

{chr(10).join('- `' + x + '`' for x in rel)}

## 审计信息

- **V1 来源定位**：以底本卷章锚点定位；R 段为中文转述或转述·推断。
- **V2 可执行性**：含触发条件、步骤、预期产出与判停条件。
- **V3 边界审查**：区分原著原意、译者/编者层与迁移应用。
- **底本**：见本册 README.md 与 BOOKS.md 的底本与版本边界一节。
- **迁移方式**：2026-12-24 由早期扁平卡迁移，正文按原卡保留、分节归一。
- **蒸馏日期**：2026-12-24。{audit_extra}
"""

def migrate(book, dry=False):
    meta = META[book]
    base = os.path.join(ROOT, book)
    report = []
    for kind, sub in (("book", "skills"), ("cross", "cross-book")):
        d = os.path.join(base, sub)
        if not os.path.isdir(d):
            continue
        files = sorted(f for f in glob.glob(os.path.join(d, "*.md")))
        if not files:
            continue
        cards = []
        for f in files:
            text = open(f, encoding="utf-8").read()
            cards.append(build(os.path.basename(f), text, meta, kind))
        names = [c["name"] for c in cards]
        # 原 related 里可复用的同册引用
        for idx, c in enumerate(cards):
            rel = []
            for cand in re.findall(r"[A-Za-z0-9\-]+", c["old_rel"] or ""):
                for n in names:
                    if n.endswith(cand) or cand.endswith(n.split("-", 2)[-1]):
                        if n != c["name"] and n not in rel:
                            rel.append(n)
            if len(rel) < 2:
                for j in (idx - 1, idx + 1):
                    if 0 <= j < len(names) and names[j] != c["name"] and names[j] not in rel:
                        rel.append(names[j])
            c["rel"] = rel[:3]
        if dry:
            for c in cards:
                report.append((c["name"], c["title"], len(c["r"]), len(c["i"]), len(c["e"]), len(c["b"]), c["rel"]))
            continue
        for f in files:
            os.remove(f)
        for c in cards:
            out_dir = os.path.join(base, sub, c["name"])
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "SKILL.md"), "w", encoding="utf-8", newline="\n") as fh:
                fh.write(render(c, c["rel"], meta["book"]))
    return report

if __name__ == "__main__":
    book = sys.argv[1]
    dry = "--dry" in sys.argv
    rep = migrate(book, dry)
    print(json.dumps(rep if dry else {"book": book, "done": True}, ensure_ascii=False, indent=1)[:4000])
