"""把 docs/*.md 排版成一本 Word 手册。

用法：python build_docx.py
输出：D:\\my-fastapi\\docs\\AI-Place-全栈教学手册.docx
"""
import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from lxml import etree

DOCS = Path(r"D:\my-fastapi\docs")
OUT = DOCS / "AI-Place-全栈教学手册.docx"

FILES = [
    ("导读", DOCS / "00-导读.md"),
    ("第 1 章", DOCS / "01-前端构建思路.md"),
    ("第 2 章", DOCS / "02-注意事项与踩坑.md"),
    ("第 3 章", DOCS / "03-Vue-使用技巧.md"),
    ("第 4 章", DOCS / "04-FastAPI-与前端绑定.md"),
]

BODY_FONT = "Microsoft YaHei"
BODY_EA = "微软雅黑"
CODE_FONT = "Consolas"

INK = RGBColor(0x1A, 0x2B, 0x33)
DEEP = RGBColor(0x0B, 0x3A, 0x4A)
TEAL = RGBColor(0x13, 0x5F, 0x73)
CYAN = RGBColor(0x1B, 0x7F, 0x96)
QUIET = RGBColor(0x5A, 0x6B, 0x77)
CODE_INK = RGBColor(0x1F, 0x4E, 0x5F)


# ---------- 底层工具 ----------

PPR_ORDER = [
    "pStyle", "keepNext", "keepLines", "pageBreakBefore", "framePr",
    "widowControl", "numPr", "suppressLineNumbers", "pBdr", "shd", "tabs",
    "suppressAutoHyphens", "kinsoku", "wordWrap", "overflowPunct",
    "topLinePunct", "autoSpaceDE", "autoSpaceDN", "bidi", "adjustRightInd",
    "snapToGrid", "spacing", "ind", "contextualSpacing", "mirrorIndents",
    "suppressOverlap", "jc", "textDirection", "textAlignment",
    "textboxTightWrap", "outlineLvl", "divId", "cnfStyle", "rPr", "sectPr",
    "pPrChange",
]

RPR_ORDER = [
    "rStyle", "rFonts", "b", "bCs", "i", "iCs", "caps", "smallCaps", "strike",
    "dstrike", "outline", "shadow", "emboss", "imprint", "noProof",
    "snapToGrid", "vanish", "webHidden", "color", "spacing", "w", "kern",
    "position", "sz", "szCs", "highlight", "u", "effect", "bdr", "shd",
    "fitText", "vertAlign", "rtl", "cs", "em", "lang", "eastAsianLayout",
    "specVanish", "oMath",
]

TCPR_ORDER = [
    "cnfStyle", "tcW", "gridSpan", "hMerge", "vMerge", "tcBorders", "shd",
    "noWrap", "tcMar", "textDirection", "tcFitText", "vAlign", "hideMark",
]


def insert_ordered(parent, child, order):
    """按 OOXML 规定的顺序插入子元素，否则部分渲染器会误读。"""
    name = etree.QName(child).localname
    target = order.index(name) if name in order else len(order)
    for index, existing in enumerate(parent):
        current = etree.QName(existing).localname
        if current in order and order.index(current) > target:
            parent.insert(index, child)
            return
    parent.append(child)


def set_east_asia(element, name):
    rpr = element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        insert_ordered(rpr, rfonts, RPR_ORDER)
    rfonts.set(qn("w:eastAsia"), name)
    rfonts.set(qn("w:ascii"), name)
    rfonts.set(qn("w:hAnsi"), name)


def shade_paragraph(p, fill):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    insert_ordered(p._p.get_or_add_pPr(), shd, PPR_ORDER)


def shade_run(run, fill):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    insert_ordered(run._r.get_or_add_rPr(), shd, RPR_ORDER)


def shade_cell(cell, fill):
    tcpr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    insert_ordered(tcpr, shd, TCPR_ORDER)


def paragraph_border(p, edge="bottom", color="C9DCE4", size=6, space=4):
    ppr = p._p.get_or_add_pPr()
    pbdr = ppr.find(qn("w:pBdr"))
    if pbdr is None:
        pbdr = OxmlElement("w:pBdr")
        insert_ordered(ppr, pbdr, PPR_ORDER)
    el = OxmlElement(f"w:{edge}")
    el.set(qn("w:val"), "single")
    el.set(qn("w:sz"), str(size))
    el.set(qn("w:space"), str(space))
    el.set(qn("w:color"), color)
    pbdr.append(el)


def add_field(paragraph, code):
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = f" {code} "
    sep = OxmlElement("w:fldChar")
    sep.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = "1"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.append(begin)
    run._r.append(instr)
    run._r.append(sep)
    run._r.append(text)
    run._r.append(end)


def add_hyperlink(paragraph, url, text, size, color, bold=False):
    part = paragraph.part
    r_id = part.relate_to(url, RT.HYPERLINK, is_external=True)
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"), r_id)
    run = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")

    rfonts = OxmlElement("w:rFonts")
    rfonts.set(qn("w:ascii"), BODY_FONT)
    rfonts.set(qn("w:hAnsi"), BODY_FONT)
    rfonts.set(qn("w:eastAsia"), BODY_EA)
    rpr.append(rfonts)

    if bold:
        rpr.append(OxmlElement("w:b"))

    c = OxmlElement("w:color")
    c.set(qn("w:val"), "1B7F96")
    rpr.append(c)

    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(size * 2)))
    rpr.append(sz)

    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rpr.append(u)

    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = text

    run.append(rpr)
    run.append(t)
    link.append(run)
    paragraph._p.append(link)


# ---------- 行内解析 ----------

INLINE = re.compile(r"(`[^`]+`|\*\*[^*]+\*\*|\[[^\]]*\]\([^)]*\)|\*[^*\n]+\*)")


def style_run(run, size=10.5, color=INK, bold=False, mono=False):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    if mono:
        run.font.name = CODE_FONT
        rfonts = run._r.get_or_add_rPr().find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            run._r.get_or_add_rPr().append(rfonts)
        rfonts.set(qn("w:ascii"), CODE_FONT)
        rfonts.set(qn("w:hAnsi"), CODE_FONT)
        rfonts.set(qn("w:eastAsia"), BODY_EA)
    else:
        run.font.name = BODY_FONT
        set_east_asia(run._r, BODY_EA)


def add_inline(paragraph, text, size=10.5, color=INK, bold=False):
    pos = 0
    for match in INLINE.finditer(text):
        if match.start() > pos:
            run = paragraph.add_run(text[pos : match.start()])
            style_run(run, size, color, bold)

        token = match.group(0)
        if token.startswith("`"):
            run = paragraph.add_run(token[1:-1])
            style_run(run, size - 0.5, CODE_INK, bold, mono=True)
            shade_run(run, "EDF3F6")
        elif token.startswith("**"):
            inner = token[2:-2]
            if "`" in inner:
                # **`code`** 这种嵌套：递归一遍，保持粗体
                add_inline(paragraph, inner, size, color, True)
            else:
                run = paragraph.add_run(inner)
                style_run(run, size, color, True)
        elif token.startswith("*"):
            inner = token[1:-1]
            paragraph_of = paragraph
            start = len(paragraph_of.runs)
            add_inline(paragraph_of, inner, size, color, bold)
            for run in paragraph_of.runs[start:]:
                run.italic = True
        else:
            label, url = re.match(r"\[([^\]]*)\]\(([^)]*)\)", token).groups()
            if url.startswith("http"):
                add_hyperlink(paragraph, url, label, size, color, bold)
            else:
                run = paragraph.add_run(label)
                style_run(run, size, color, bold)
        pos = match.end()

    if pos < len(text):
        run = paragraph.add_run(text[pos:])
        style_run(run, size, color, bold)


# ---------- 块级解析 ----------

def split_row(line):
    inner = line.strip()
    if inner.startswith("|"):
        inner = inner[1:]
    if inner.endswith("|"):
        inner = inner[:-1]
    cells, buf, in_code = [], "", False
    for ch in inner:
        if ch == "`":
            in_code = not in_code
            buf += ch
        elif ch == "|" and not in_code:
            cells.append(buf.strip())
            buf = ""
        else:
            buf += ch
    cells.append(buf.strip())
    return cells


def is_separator(cells):
    return all(re.fullmatch(r":?-{2,}:?", c) for c in cells) and cells


def add_table(doc, rows):
    header, body = rows[0], rows[1:]
    table = doc.add_table(rows=1 + len(body), cols=len(header))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True

    for i, text in enumerate(header):
        cell = table.cell(0, i)
        cell.paragraphs[0].paragraph_format.space_after = Pt(2)
        add_inline(cell.paragraphs[0], text, 9.5, DEEP, True)
        shade_cell(cell, "E6F0F4")

    for r, row in enumerate(body, start=1):
        for i in range(len(header)):
            text = row[i] if i < len(row) else ""
            cell = table.cell(r, i)
            cell.paragraphs[0].paragraph_format.space_after = Pt(2)
            add_inline(cell.paragraphs[0], text, 9.5, INK)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(4)
    spacer.paragraph_format.line_spacing = 0.6


def add_code(doc, lines):
    tight = len(lines) <= 16
    for i, line in enumerate(lines):
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.space_before = Pt(6 if i == 0 else 0)
        pf.space_after = Pt(6 if i == len(lines) - 1 else 0)
        pf.line_spacing = 1.0
        pf.left_indent = Cm(0.35)
        if tight and i < len(lines) - 1:
            pf.keep_with_next = True
        shade_paragraph(p, "F3F7F9")
        run = p.add_run(line if line else " ")
        style_run(run, 8.8, RGBColor(0x24, 0x33, 0x3B), mono=True)


def add_quote(doc, text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(0.55)
    pf.space_before = Pt(3)
    pf.space_after = Pt(9)
    paragraph_border(p, "left", "8FCFE0", 18, 8)
    add_inline(p, text, 10, RGBColor(0x44, 0x56, 0x62))
    for run in p.runs:
        run.italic = True


def add_rule(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(10)
    paragraph_border(p, "bottom", "D8E6EC", 6, 1)


# ---------- 文档骨架 ----------

def configure_styles(doc):
    styles = doc.styles

    normal = styles["Normal"]
    normal.font.name = BODY_FONT
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = INK
    set_east_asia(normal.element, BODY_EA)
    normal.paragraph_format.line_spacing = 1.55
    normal.paragraph_format.space_after = Pt(6)

    specs = {
        "Heading 1": (19, DEEP, 20, 12),
        "Heading 2": (14, TEAL, 16, 8),
        "Heading 3": (11.5, CYAN, 12, 6),
        "Heading 4": (10.5, CYAN, 10, 4),
    }
    for name, (size, color, before, after) in specs.items():
        st = styles[name]
        st.font.name = BODY_FONT
        st.font.size = Pt(size)
        st.font.bold = True
        st.font.color.rgb = color
        set_east_asia(st.element, BODY_EA)
        st.paragraph_format.space_before = Pt(before)
        st.paragraph_format.space_after = Pt(after)
        st.paragraph_format.line_spacing = 1.3
        st.paragraph_format.keep_with_next = True

    styles["Heading 1"].paragraph_format.page_break_before = True


def add_cover(doc):
    for _ in range(6):
        doc.add_paragraph()

    label = doc.add_paragraph()
    label.paragraph_format.space_after = Pt(10)
    run = label.add_run("AI  PLACE   ·   全栈教学")
    style_run(run, 11, QUIET)
    run.font.all_caps = True
    rpr = run._r.get_or_add_rPr()
    spacing = OxmlElement("w:spacing")
    spacing.set(qn("w:val"), "120")
    insert_ordered(rpr, spacing, RPR_ORDER)

    title = doc.add_paragraph()
    title.paragraph_format.space_after = Pt(10)
    title.paragraph_format.line_spacing = 1.25
    run = title.add_run("从一张主视觉图\n到能上线的个人主页")
    style_run(run, 30, DEEP, True)

    sub = doc.add_paragraph()
    sub.paragraph_format.space_after = Pt(26)
    run = sub.add_run("Vue 3 + FastAPI 的构建思路、踩坑清单与实战手册")
    style_run(run, 13, TEAL)

    rule = doc.add_paragraph()
    rule.paragraph_format.space_after = Pt(26)
    paragraph_border(rule, "bottom", "1B7F96", 10, 1)

    for text in (
        "教材来源： D:\\my-fastapi 实际工程源码",
        "章节构成： 导读 + 4 章 · 约 1,270 行文档",
        "配套版本： Vue 3.5 / Vite 8 / Tailwind 4 / FastAPI 0.165",
    ):
        line = doc.add_paragraph()
        line.paragraph_format.space_after = Pt(6)
        run = line.add_run(text)
        style_run(run, 10, QUIET)

    doc.add_paragraph()
    note = doc.add_paragraph()
    run = note.add_run("每一节都指向仓库里的具体文件和行号。\n边打开代码边读，效果最好。")
    style_run(run, 10, QUIET)
    run.italic = True


def add_preview(doc):
    head = doc.add_paragraph()
    head.paragraph_format.page_break_before = True
    head.paragraph_format.space_before = Pt(14)
    head.paragraph_format.space_after = Pt(6)
    run = head.add_run("成品预览")
    style_run(run, 22, DEEP, True)
    paragraph_border(head, "bottom", "1B7F96", 10, 6)

    sub = doc.add_paragraph()
    sub.paragraph_format.space_before = Pt(4)
    sub.paragraph_format.space_after = Pt(10)
    run = sub.add_run("下面这套页面，就是本手册所讲的代码跑出来的样子。")
    style_run(run, 10, QUIET)

    shots = [
        (DOCS.parent / "AI_Place" / "preview" / "preview-home.png", "首页：主视觉 + 大标题 + HUD 面板"),
        (DOCS.parent / "AI_Place" / "preview" / "preview-works.png", "作品页：卡片网格 + 编号视觉 + 标签"),
    ]
    for path, caption in shots:
        if not path.exists():
            continue
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(3)
        p.add_run().add_picture(str(path), width=Cm(11.8))

        cap = doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.paragraph_format.space_after = Pt(10)
        run = cap.add_run(caption)
        style_run(run, 9, QUIET)
        run.italic = True


def add_toc(doc, entries):
    head = doc.add_paragraph()
    head.paragraph_format.page_break_before = True
    head.paragraph_format.space_before = Pt(0)
    head.paragraph_format.space_after = Pt(18)
    run = head.add_run("目　录")
    style_run(run, 22, DEEP, True)
    paragraph_border(head, "bottom", "1B7F96", 10, 6)

    for level, text in entries:
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.space_before = Pt(3.5 if level == 1 else 0)
        pf.space_after = Pt(0)
        pf.line_spacing = 1.0
        if level == 1:
            add_inline(p, text, 10, DEEP, True)
        else:
            pf.left_indent = Cm(0.9)
            add_inline(p, text, 8.5, QUIET)


def add_header_footer(section):
    section.different_first_page_header_footer = True

    header = section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = header.add_run("AI Place · 全栈教学手册")
    style_run(run, 8.5, QUIET)
    paragraph_border(header, "bottom", "DCE8ED", 4, 4)

    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run("— ")
    style_run(run, 9, QUIET)
    add_field(footer, "PAGE")
    run = footer.add_run(" —")
    style_run(run, 9, QUIET)


def parse_markdown(doc, path):
    lines = path.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        if stripped.startswith("```"):
            i += 1
            block = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                block.append(lines[i].rstrip())
                i += 1
            i += 1
            add_code(doc, block)
            continue

        if stripped.startswith("|") and i + 1 < len(lines):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = split_row(lines[i])
                if not is_separator(cells):
                    rows.append(cells)
                i += 1
            if rows:
                add_table(doc, rows)
            continue

        if stripped == "---":
            add_rule(doc)
            i += 1
            continue

        if stripped.startswith("#"):
            level = len(stripped) - len(stripped.lstrip("#"))
            text = stripped[level:].strip()
            doc.add_paragraph(style=f"Heading {min(level, 4)}")
            paragraph = doc.paragraphs[-1]
            add_inline(paragraph, text, 19 if level == 1 else 14 if level == 2 else 11.5,
                       DEEP if level == 1 else TEAL if level == 2 else CYAN,
                       True)
            if level == 1:
                paragraph_border(paragraph, "bottom", "BFDDE7", 8, 6)
            i += 1
            continue

        if stripped.startswith(">"):
            add_quote(doc, stripped.lstrip("> ").strip())
            i += 1
            continue

        if re.match(r"^- \[ \]", stripped) or re.match(r"^- \[x\]", stripped):
            text = stripped[6:].strip()
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.5)
            p.paragraph_format.space_after = Pt(3)
            run = p.add_run("☐  ")
            style_run(run, 10.5, CYAN)
            add_inline(p, text)
            i += 1
            continue

        if re.match(r"^[-*] ", stripped):
            p = doc.add_paragraph(style="List Bullet")
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.left_indent = Cm(0.75)
            add_inline(p, stripped[2:].strip())
            i += 1
            continue

        m = re.match(r"^(\d+)\. ", stripped)
        if m:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.75)
            p.paragraph_format.first_line_indent = Cm(-0.55)
            p.paragraph_format.space_after = Pt(3)
            run = p.add_run(f"{m.group(1)}. ")
            style_run(run, 10.5, CYAN, True)
            add_inline(p, stripped[m.end():].strip())
            i += 1
            continue

        p = doc.add_paragraph()
        add_inline(p, stripped)
        i += 1


def collect_headings():
    """只采集正文里的标题；代码块里的 # 注释不算。

    导读很短，目录里只留章名，把版面让给后面四章。
    """
    entries = []
    for index, (_, path) in enumerate(FILES):
        in_code = False
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            if line.startswith("## "):
                if index > 0:
                    entries.append((2, line[3:].strip()))
            elif line.startswith("# "):
                entries.append((1, line[2:].strip()))
    return entries


def main():
    doc = Document()
    configure_styles(doc)

    section = doc.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.2)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(2.3)
    section.right_margin = Cm(2.3)
    add_header_footer(section)

    add_cover(doc)
    add_preview(doc)
    add_toc(doc, collect_headings())

    for _, path in FILES:
        parse_markdown(doc, path)

    doc.core_properties.title = "从一张主视觉图到能上线的个人主页"
    doc.core_properties.subject = "Vue 3 + FastAPI 全栈教学手册"
    doc.core_properties.author = "AI Place"
    doc.save(OUT)
    print(f"saved: {OUT}")


if __name__ == "__main__":
    main()
