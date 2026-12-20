#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بناء ملفّ مستقلّ للمجلّد الثاني (متنTome 2 وحده) بنفس إخراج المجلّد الأول.

يعيد استعمال محرّك `build_book.py` (الأنماط، الهوامش، الترويسات، الفهرس…)
ويستبدل المادّة التمهيدية بمادّةٍ خاصّة بالمجلّد الثاني.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import build_book as bb  # noqa: E402
from docx import Document  # noqa: E402
from docx.enum.section import WD_SECTION  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: E402

T2_PREFIXES = ("12_t2_", "12_t3_")
STAGE = os.path.join(bb.OUT_DIR, "_t2_src")
OUT = os.path.join(bb.OUT_DIR, "Casanova_Tome2_AR.docx")
BOOK_TITLE = "تاريخ حياتي — المجلّد الثاني"


def stage_content():
    os.makedirs(STAGE, exist_ok=True)
    for f in os.listdir(STAGE):
        if f.endswith(".md"):
            os.remove(os.path.join(STAGE, f))
    n = 0
    for f in sorted(os.listdir(bb.CONTENT_DIR), key=bb.content_sort_key):
        if f.endswith(".md") and f.startswith(T2_PREFIXES):
            shutil.copy(os.path.join(bb.CONTENT_DIR, f), os.path.join(STAGE, f))
            n += 1
    return n


def title_page(document):
    for _ in range(3):
        bb.page_break(document) if False else None
    p = document.add_paragraph()
    bb.paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=40, after=0,
                     indent_first=0)
    r = p.add_run("جاكومو كازانوفا")
    bb.set_run_rtl(r, size=13, color=bb.INK_SOFT)

    bb.ornament(document, "❖", size=13, before=18, after=26)

    bb.centered(document, "تاريخ حياتي", 34, bold=True, after=4, spacing_pt=1.2)
    bb.thin_rule(document, pct=30, before=8, after=14)
    bb.centered(document, "المجلّد الثاني", 16, color=bb.INK_SOFT, after=2, spacing_pt=1.4)
    bb.centered(document, "١٧٤٤ — ١٧٤٨ وما بعدها", 10, italic=True, color=bb.GREY, after=0)

    p = document.add_paragraph()
    bb.paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=54, after=0,
                     indent_first=0)
    r = p.add_run("مذكّراتٌ كتبها بنفسه في دُكس، في بوهيميا")
    bb.set_run_rtl(r, size=11, italic=True, color=bb.INK_SOFT)
    bb.page_break(document)


def edition_note(document):
    p = document.add_paragraph()
    bb.paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=6, after=6,
                     indent_first=0)
    r = p.add_run("ملاحظة الناشر")
    bb.set_run_rtl(r, size=15, bold=True)
    bb.thin_rule(document, pct=20, before=0, after=14)

    paras = [
        "هذا هو المجلّد الثاني من «تاريخ حياتي» لجاكومو كازانوفا، مُترجمًا عن النصّ الفرنسي "
        "كما ورد في نسخة المخطوط، لا عن ترجمةٍ وسيطة ولا عن تنقيحٍ مُهذَّب. والمتن يتابع سرد "
        "المجلّد الأول من سنة ١٧٤٤، حيث انتهى إلى البندقية وماتيو بورساتي ومسرح «سان صموئيل»، "
        "ويمضي إلى رُوما ونابولي وپاريس وڤيينا ومانتوا، وينتهي — في هذا الجزء — عند پارما "
        "سنة ١٧٤٨.",
        "اعتمدنا في تفريغ المتن طبعة «المكتبة الرقمية الرومندية» المنقولة عن مخطوط دُكس، ولم "
        "يُنقل منها إلا المتن؛ أما حواشيها ومقدّماتها فلم تُترجم. وقد صُحّحت مواضع القطع في "
        "المخطوط، وأُشير إليها في الحواشي حيث لزم.",
        "والمواضع الجنسية نُقلت صريحةً كما في الأصل، من غير تلطيف ولا حذف، لأن النصّ يعتمد "
        "عليها في تصوير طباع الراوي وأخلاق عصره؛ وقد كان الناشرون في القرن التاسع عشر "
        "يحذفونها، فكان المحذوف يُفسد المعنى ويُبقي الأثر بلا سببه.",
        "وأسماء الأعلام نُقلت نقلًا صوتيًّا إلى العربية، وأُبقيت المصطلحات الإيطالية "
        "والفرنسية الدالّة (مثل «الفرعون»، «الطبع»، «الغونز») مشروحةً في الحاشية عند أوّل ورودها.",
        "وقد رُقّمت الفصول ترقيمًا متّصلًا مع المجلّد الأول، لأن الأصل يقسم السرد إلى فصولٍ "
        "متباعدة الأطوال، فرأينا أن يكون الترقيم واحدًا في المجلّدين ليكون المرجع واحدًا.",
    ]
    for t in paras:
        bb.add_marked_paragraph(document, t, bb._REAL_FM, size=11.5, indent=0.8, line=20, after=6)
    bb.page_break(document)


def end_page(document):
    p = document.add_paragraph()
    bb.paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=60, after=0,
                     indent_first=0)
    r = p.add_run("❖")
    bb.set_run_rtl(r, size=14, color=bb.GREY)
    bb.centered(document, "إلى هنا ينتهي ما أُنجز من المجلّد الثاني", 12, color=bb.INK_SOFT,
                after=6)
    bb.centered(document, "ويُستأنف السرد في الأجزاء التالية من هذا المجلّد", 10.5,
                italic=True, color=bb.GREY, after=0)


def build():
    n = stage_content()
    bb.CONTENT_DIR = STAGE
    document = Document()
    bb.build_styles(document)
    bb.setup_settings(document)

    props = document.core_properties
    props.title = BOOK_TITLE
    props.subject = "مذكّرات جاكومو كازانوفا — المجلّد الثاني"
    props.author = "جاكومو كازانوفا"
    props.language = "ar"
    props.keywords = "كازانوفا، مذكّرات، القرن الثامن عشر، ترجمة عربية"
    props.comments = "ترجمة عربية كاملة عن النصّ الفرنسي — إخراج كتابي"

    fm = bb.FootnoteManager(document)
    bb._REAL_FM = fm

    sec1 = document.sections[0]
    bb.setup_section(sec1, first_section=True)
    bb.set_page_numbering(sec1, fmt="lowerRoman", start=1)
    sec1.different_first_page_header_footer = True

    title_page(document)
    edition_note(document)
    bb.build_toc(document)

    sec2 = document.add_section(WD_SECTION.ODD_PAGE)
    bb.setup_section(sec2)
    bb.set_page_numbering(sec2, fmt="decimal", start=1)
    bb.build_headers_footers(sec2, book_title=BOOK_TITLE)
    bb.render_body(document)

    sec3 = document.add_section(WD_SECTION.ODD_PAGE)
    bb.setup_section(sec3)
    bb.set_page_numbering(sec3, fmt="decimal")
    bb.build_headers_footers(sec3, book_title=BOOK_TITLE)
    bb.build_index(document)
    end_page(document)

    bb.reorder_settings(document)
    fm.attach()
    os.makedirs(bb.OUT_DIR, exist_ok=True)
    document.save(OUT)

    words = 0
    for f in sorted(os.listdir(STAGE), key=bb.content_sort_key):
        words += len(open(os.path.join(STAGE, f), encoding="utf-8").read().split())
    chapters = sum(1 for p in document.paragraphs if p.text.strip().startswith("الفصل "))
    print(f"saved: {OUT} | files: {n} | footnotes: {len(fm.items)} | chapters: {chapters} | words: {words}")
    return OUT


if __name__ == "__main__":
    build()
