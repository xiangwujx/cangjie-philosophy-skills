# -*- coding: utf-8 -*-
"""宗教学卷（并入仓颉哲学库）：扫描「名著简牍·宗教学」目录，去重生成 tools/catalog-religion.json，
并在 README 末尾追加「宗教学卷规模总表（28 册）」小节（旧表一律不动）。

编号：目录编号自 p220 起；README 序号自 241 起（承接既有 240 行）。
状态列写法与既有表一致：「待蒸馏」→ 由 religion_mkbook.py 回写为「N 张」。
"""
import os, json, re, io
from pypinyin import lazy_pinyin

ROOT = r"C:\cj\phil"
BASE = r"E:\吴翔\书籍\哲学书\名著简牍\宗教学"
SUBJECT = "宗教学"
START_IDX = 220
START_NO = 241
TAG = re.compile(r"[\s]*(SY|LY|FY|WY|TS|JG|Y|J|@)$")

bases = {}
for fn in os.listdir(BASE):
    stem, ext = os.path.splitext(fn)
    if ext.lower() not in (".md", ".docx"):
        continue
    bases.setdefault(stem, {})[ext.lower()] = fn

items = []
for stem, exts in bases.items():
    fn = exts.get(".md") or exts.get(".docx")
    label = stem.strip()
    for _ in range(2):
        label = TAG.sub("", label).strip()
    m = re.match(r"^(.*?)《(.+?)》$", label)
    if m:
        author, title = m.group(1).strip(), m.group(2).strip()
    else:
        author, title = "", label
    items.append({"subject": SUBJECT, "label": label, "author": author,
                  "title": title, "src": fn})

uniq = {}
for it in items:
    key = (it["author"], it["title"])
    old = uniq.get(key)
    if old is None or (old["src"].lower().endswith(".docx") and it["src"].lower().endswith(".md")):
        uniq[key] = it
items = sorted(uniq.values(), key=lambda it: it["label"])

catalog = []
for i, it in enumerate(items):
    py = "-".join(lazy_pinyin(it["title"]))[:60].strip("-")
    py = re.sub(r"[^a-z0-9\-]", "", py) or "book"
    catalog.append({"idx": "p%03d" % (START_IDX + i),
                    "no": START_NO + i,
                    "dir": "p%03d-%s" % (START_IDX + i, py),
                    "label": it["label"],
                    "author": it["author"] or "（待补）",
                    "title": it["title"],
                    "subject": SUBJECT,
                    "src": it["src"]})

os.makedirs(os.path.join(ROOT, "tools"), exist_ok=True)
io.open(os.path.join(ROOT, "tools", "catalog-religion.json"), "w", encoding="utf-8", newline="\n").write(
    json.dumps(catalog, ensure_ascii=False, indent=1))

rows = ["## 宗教学卷规模总表（%d 册）" % len(catalog), "",
        "本卷为并入本库的第二个学科卷（2026-12-24 起），源稿为「名著简牍·宗教学」目录（同名 .md/.docx 取 .md），去重后共 **%d 册**，编号接续 p220 起；上表 240 行不因本卷改动。" % len(catalog), "",
        "| # | 书目 | Skill 数 | 目录 |", "|---|---|---|---|"]
for c in catalog:
    rows.append("| %d | %s | 待蒸馏 | `books/%s/` |" % (c["no"], c["label"], c["dir"]))
rows.append("")

rp = os.path.join(ROOT, "README.md")
txt = io.open(rp, encoding="utf-8").read() if os.path.exists(rp) else ""
if "## 宗教学卷规模总表" not in txt:
    txt = txt.rstrip("\n") + "\n\n" + "\n".join(rows) + "\n"
    io.open(rp, "w", encoding="utf-8", newline="\n").write(txt)
    print("README 追加宗教学卷小节")
else:
    print("README 已有宗教学卷小节，跳过")

print("catalog", len(catalog), catalog[0]["idx"], "-", catalog[-1]["idx"])
