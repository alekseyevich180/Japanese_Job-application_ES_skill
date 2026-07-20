from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

TOOL_DIR = Path(__file__).resolve().parent
VENDOR_DIR = TOOL_DIR / "vendor"
if VENDOR_DIR.is_dir():
    sys.path.insert(0, str(VENDOR_DIR))

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

import pykakasi  # noqa: E402


KANJI_RE = re.compile(r"[\u3400-\u9fff]")
KANA_RE = re.compile(r"[\u3040-\u30ff]")


def set_run_font(run, size=11, bold=False, color=None, font="Yu Gothic"):
    run.font.name = "Calibri"
    run._element.get_or_add_rPr().rFonts.set(qn("w:ascii"), "Calibri")
    run._element.get_or_add_rPr().rFonts.set(qn("w:hAnsi"), "Calibri")
    run._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), font)
    run.font.size = Pt(size)
    run.bold = bold
    if color:
        run.font.color.rgb = RGBColor.from_string(color)


def r_pr(size_half_points: int, bold=False, font="Yu Gothic"):
    props = OxmlElement("w:rPr")
    fonts = OxmlElement("w:rFonts")
    fonts.set(qn("w:ascii"), "Calibri")
    fonts.set(qn("w:hAnsi"), "Calibri")
    fonts.set(qn("w:eastAsia"), font)
    props.append(fonts)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(size_half_points))
    props.append(sz)
    sz_cs = OxmlElement("w:szCs")
    sz_cs.set(qn("w:val"), str(size_half_points))
    props.append(sz_cs)
    if bold:
        props.append(OxmlElement("w:b"))
    return props


def make_text_run(text: str, size_half_points: int, bold=False):
    run = OxmlElement("w:r")
    run.append(r_pr(size_half_points, bold=bold))
    t = OxmlElement("w:t")
    if text.startswith(" ") or text.endswith(" "):
        t.set(qn("xml:space"), "preserve")
    t.text = text
    run.append(t)
    return run


def append_ruby(paragraph, base: str, ruby: str, base_size=11, ruby_size=6, bold=False):
    ruby_el = OxmlElement("w:ruby")
    pr = OxmlElement("w:rubyPr")
    for tag, val in [
        ("w:rubyAlign", "center"),
        ("w:hps", str(ruby_size * 2)),
        ("w:hpsRaise", "18"),
        ("w:hpsBaseText", str(base_size * 2)),
        ("w:lid", "ja-JP"),
    ]:
        el = OxmlElement(tag)
        el.set(qn("w:val"), val)
        pr.append(el)
    ruby_el.append(pr)

    rt = OxmlElement("w:rt")
    rt.append(make_text_run(ruby, ruby_size * 2, bold=False))
    ruby_el.append(rt)

    rb = OxmlElement("w:rubyBase")
    rb.append(make_text_run(base, base_size * 2, bold=bold))
    ruby_el.append(rb)
    paragraph._p.append(ruby_el)


def setup_doc(doc: Document):
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(0.85)
    section.right_margin = Inches(0.85)
    section.header_distance = Inches(0.492)
    section.footer_distance = Inches(0.492)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Yu Gothic")
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(8)
    normal.paragraph_format.line_spacing = 1.45

    for style_name, size, color, before, after in [
        ("Heading 1", 16, "2E74B5", 16, 8),
        ("Heading 2", 13, "2E74B5", 12, 6),
        ("Heading 3", 12, "1F4D78", 8, 4),
    ]:
        style = styles[style_name]
        style.font.name = "Calibri"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Yu Gothic")
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string(color)
        style.font.bold = True
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True


def should_add_ruby(line: str, orig: str, hira: str) -> bool:
    if not KANA_RE.search(line):
        return False
    if not KANJI_RE.search(orig):
        return False
    if orig == hira or not hira:
        return False
    if re.fullmatch(r"[A-Za-z0-9_\-]+", orig):
        return False
    return True


def add_ruby_text(paragraph, text: str, kakasi, base_size=11, bold=False):
    for item in kakasi.convert(text):
        orig = item.get("orig", "")
        hira = item.get("hira", "")
        if should_add_ruby(text, orig, hira):
            append_ruby(paragraph, orig, hira, base_size=base_size, bold=bold)
        else:
            run = paragraph.add_run(orig)
            set_run_font(run, size=base_size, bold=bold)


def add_markdown_line(doc: Document, line: str, kakasi):
    raw = line.rstrip()
    if not raw:
        doc.add_paragraph()
        return

    if raw.startswith("# "):
        p = doc.add_paragraph(style="Heading 1")
        add_ruby_text(p, raw[2:].strip(), kakasi, base_size=15, bold=True)
        return
    if raw.startswith("## "):
        p = doc.add_paragraph(style="Heading 2")
        add_ruby_text(p, raw[3:].strip(), kakasi, base_size=13, bold=True)
        return

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.line_spacing = 1.45
    add_ruby_text(p, raw, kakasi, base_size=11, bold=False)


def build(source: Path, output: Path, title_text: str = "面接稿（ルビ付き）"):
    text = source.read_text(encoding="utf-8-sig")
    kakasi = pykakasi.kakasi()

    doc = Document()
    setup_doc(doc)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.LEFT
    title.paragraph_format.space_after = Pt(10)
    run = title.add_run(title_text)
    set_run_font(run, size=18, bold=True, color="0B2545")

    for line in text.splitlines():
        add_markdown_line(doc, line, kakasi)

    core = doc.core_properties
    core.title = title_text
    core.subject = "面接準備"
    core.keywords = "面接稿, ルビ"

    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output)


def main():
    parser = argparse.ArgumentParser(
        description="Convert a Markdown interview script to a DOCX file with Japanese furigana."
    )
    parser.add_argument("source", type=Path, help="UTF-8 Markdown source file")
    parser.add_argument("--out", type=Path, required=True, help="Output DOCX path")
    parser.add_argument(
        "--title", type=str, default="面接稿（ルビ付き）", help="Document title"
    )
    args = parser.parse_args()
    build(args.source, args.out, title_text=args.title)
    print(args.out)


if __name__ == "__main__":
    main()
