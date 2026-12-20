# -*- coding: utf-8 -*-
"""
بناء نسخة كتاب احترافية (A5، من اليمين إلى اليسار، جاهزة للطباعة على الوجهين)
من ملفات المحتوى المبسّطة في book/content/.
التشغيل:  python3 tools/build_book.py
الناتج:   book_out/Casanova_Tome1_AR_print.docx
"""
import os, re
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.opc.part import Part
from docx.opc.packuri import PackURI
from docx.opc.constants import RELATIONSHIP_TYPE as RT

ARABIC_FONT = "Amiri"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT_DIR = os.path.join(ROOT, "book", "content")
OUT_DIR = os.path.join(ROOT, "book_out")
OUT_PATH = os.path.join(OUT_DIR, "Casanova_Tome1_AR_print.docx")

INK = RGBColor(0x14, 0x14, 0x14)
INK_SOFT = RGBColor(0x3A, 0x3A, 0x3A)
GREY = RGBColor(0x77, 0x77, 0x77)
RULE_GREY = "9A9A9A"

SECTPR_ORDER = ["w:footnotePr", "w:endnotePr", "w:type", "w:pgSz", "w:pgMar", "w:paperSrc",
                "w:pgBorders", "w:lnNumType", "w:pgNumType", "w:cols", "w:formProt",
                "w:vAlign", "w:noEndnote", "w:titlePg", "w:textDirection", "w:bidi",
                "w:rtlGutter", "w:docGrid", "w:printerSettings", "w:sectPrChange"]
PPR_ORDER = ["w:pStyle", "w:keepNext", "w:keepLines", "w:pageBreakBefore", "w:framePr",
             "w:widowControl", "w:numPr", "w:suppressLineNumbers", "w:pBdr", "w:shd",
             "w:tabs", "w:suppressAutoHyphens", "w:kinsoku", "w:wordWrap", "w:overflowPunct",
             "w:topLinePunct", "w:autoSpaceDE", "w:autoSpaceDN", "w:bidi", "w:adjustRightInd",
             "w:snapToGrid", "w:spacing", "w:ind", "w:contextualSpacing", "w:mirrorIndents",
             "w:suppressOverlap", "w:jc", "w:textDirection", "w:textAlignment",
             "w:textboxTightWrap", "w:outlineLvl", "w:divId", "w:cnfStyle", "w:rPr",
             "w:sectPr", "w:pPrChange"]
RPR_ORDER = ["w:rStyle", "w:rFonts", "w:b", "w:bCs", "w:i", "w:iCs", "w:caps", "w:smallCaps",
             "w:strike", "w:dstrike", "w:outline", "w:shadow", "w:emboss", "w:imprint",
             "w:noProof", "w:snapToGrid", "w:vanish", "w:webHidden", "w:color", "w:spacing",
             "w:w", "w:kern", "w:position", "w:sz", "w:szCs", "w:highlight", "w:u", "w:effect",
             "w:bdr", "w:shd", "w:fitText", "w:vertAlign", "w:rtl", "w:cs", "w:em", "w:lang",
             "w:eastAsianLayout", "w:specVanish", "w:oMath"]


# ---------------------------------------------------------------- xml helpers
def _el(tag, **attrs):
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn(k), v)
    return e


def insert_ordered(parent, child, order):
    """يُدخل العنصر في موضعه الصحيح حسب ترتيب مخطط OOXML."""
    tag = child.tag.split("}")[-1]
    name = "w:" + tag
    idx = order.index(name) if name in order else len(order)
    for existing in parent:
        etag = "w:" + existing.tag.split("}")[-1]
        eidx = order.index(etag) if etag in order else len(order)
        if eidx > idx:
            existing.addprevious(child)
            return child
    parent.append(child)
    return child


def set_run_rtl(run, font=ARABIC_FONT, size=None, bold=None, italic=None,
                color=None, spacing_pt=None, allcaps=False):
    rPr = run._element.get_or_add_rPr()
    fonts = _el("w:rFonts", **{"w:cs": font, "w:ascii": font,
                               "w:hAnsi": font, "w:eastAsia": font})
    insert_ordered(rPr, fonts, RPR_ORDER)
    insert_ordered(rPr, _el("w:rtl", **{"w:val": "1"}), RPR_ORDER)
    insert_ordered(rPr, _el("w:lang", **{"w:bidi": "ar-SA"}), RPR_ORDER)
    if size is not None:
        run.font.size = Pt(size)
        insert_ordered(rPr, _el("w:szCs", **{"w:val": str(int(size * 2))}), RPR_ORDER)
    if bold is not None:
        run.font.bold = bold
        insert_ordered(rPr, _el("w:bCs", **{"w:val": "1" if bold else "0"}), RPR_ORDER)
    if italic is not None:
        run.font.italic = italic
        insert_ordered(rPr, _el("w:iCs", **{"w:val": "1" if italic else "0"}), RPR_ORDER)
    if color is not None:
        run.font.color.rgb = color
    if spacing_pt is not None:
        insert_ordered(rPr, _el("w:spacing", **{"w:val": str(int(spacing_pt * 20))}), RPR_ORDER)
    if allcaps:
        insert_ordered(rPr, _el("w:smallCaps", **{"w:val": "1"}), RPR_ORDER)


def paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line=None, spacing=1.3,
                  before=0, after=0, indent_first=0, right=0, left=0,
                  keep_next=False, keep_lines=False, widow=True):
    pPr = p._element.get_or_add_pPr()
    insert_ordered(pPr, _el("w:bidi", **{"w:val": "1"}), PPR_ORDER)
    insert_ordered(pPr, _el("w:widowControl", **{"w:val": "1" if widow else "0"}), PPR_ORDER)
    if keep_next:
        insert_ordered(pPr, _el("w:keepNext", **{"w:val": "1"}), PPR_ORDER)
    if keep_lines:
        insert_ordered(pPr, _el("w:keepLines", **{"w:val": "1"}), PPR_ORDER)
    p.alignment = align
    pf = p.paragraph_format
    if line is not None:
        pf.line_spacing = Pt(line)
    else:
        pf.line_spacing = spacing
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    if indent_first:
        pf.first_line_indent = Cm(indent_first)
    if right:
        pf.right_indent = Cm(right)
    if left:
        pf.left_indent = Cm(left)
    return p


def bottom_border(p, sz=4, color=RULE_GREY, space=6):
    pPr = p._element.get_or_add_pPr()
    bdr = _el("w:pBdr")
    bdr.append(_el("w:bottom", **{"w:val": "single", "w:sz": str(sz),
                                  "w:space": str(space), "w:color": color}))
    insert_ordered(pPr, bdr, PPR_ORDER)


def top_border(p, sz=4, color=RULE_GREY, space=6):
    pPr = p._element.get_or_add_pPr()
    bdr = _el("w:pBdr")
    bdr.append(_el("w:top", **{"w:val": "single", "w:sz": str(sz),
                               "w:space": str(space), "w:color": color}))
    insert_ordered(pPr, bdr, PPR_ORDER)


# ---------------------------------------------------------------- footnotes
FOOTNOTES_XML_HEAD = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    '<w:footnotes xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
    '<w:footnote w:type="separator" w:id="-1"><w:p><w:pPr><w:spacing w:after="0" '
    'w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:separator/></w:r></w:p></w:footnote>'
    '<w:footnote w:type="continuationSeparator" w:id="0"><w:p><w:pPr><w:spacing w:after="0" '
    'w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:continuationSeparator/></w:r></w:p>'
    '</w:footnote>'
)
FOOTNOTES_XML_TAIL = '</w:footnotes>'


class FootnoteManager:
    def __init__(self, document):
        self.document = document
        self.items = []
        self.next_id = 1

    def add(self, paragraph, text):
        fid = self.next_id
        self.next_id += 1
        self.items.append((fid, text))
        run = paragraph.add_run()
        rPr = run._element.get_or_add_rPr()
        insert_ordered(rPr, _el("w:vertAlign", **{"w:val": "superscript"}), RPR_ORDER)
        set_run_rtl(run, size=9)
        run._element.append(_el("w:footnoteReference", **{"w:id": str(fid)}))
        return fid

    def part_xml(self):
        body = []
        for fid, text in self.items:
            esc = (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
            body.append(
                f'<w:footnote w:id="{fid}"><w:p><w:pPr>'
                '<w:widowControl/><w:bidi/>'
                '<w:spacing w:after="40" w:line="240" w:lineRule="auto"/>'
                '<w:ind w:right="283"/>'
                '<w:jc w:val="both"/>'
                '<w:rPr><w:rFonts w:ascii="Amiri" w:hAnsi="Amiri" w:cs="Amiri"/>'
                '<w:sz w:val="17"/><w:szCs w:val="17"/><w:rtl/></w:rPr></w:pPr>'
                '<w:r><w:rPr><w:rFonts w:ascii="Amiri" w:hAnsi="Amiri" w:cs="Amiri"/>'
                '<w:sz w:val="17"/><w:szCs w:val="17"/>'
                '<w:vertAlign w:val="superscript"/></w:rPr>'
                f'<w:footnoteRef/></w:r>'
                '<w:r><w:rPr><w:rFonts w:ascii="Amiri" w:hAnsi="Amiri" w:cs="Amiri"/>'
                '<w:sz w:val="17"/><w:szCs w:val="17"/><w:rtl/></w:rPr>'
                f'<w:t xml:space="preserve"> {esc}</w:t></w:r></w:p></w:footnote>')
        return FOOTNOTES_XML_HEAD + "".join(body) + FOOTNOTES_XML_TAIL

    def attach(self):
        doc_part = self.document.part
        part = Part(PackURI("/word/footnotes.xml"),
                    "application/vnd.openxmlformats-officedocument.wordprocessingml.footnotes+xml",
                    self.part_xml().encode("utf-8"), doc_part.package)
        for rId, rel in list(doc_part.rels.items()):
            if rel.reltype == RT.FOOTNOTES:
                del doc_part.rels[rId]
        doc_part.relate_to(part, RT.FOOTNOTES)


# ---------------------------------------------------------------- fields
def add_field(paragraph, instr, placeholder="", size=9, color=None, bold=False):
    r1 = paragraph.add_run()
    r1._element.append(_el("w:fldChar", **{"w:fldCharType": "begin"}))
    r2 = paragraph.add_run()
    it = _el("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = f" {instr} "
    r2._element.append(it)
    r3 = paragraph.add_run()
    r3._element.append(_el("w:fldChar", **{"w:fldCharType": "separate"}))
    r4 = paragraph.add_run(placeholder)
    set_run_rtl(r4, size=size, color=color, bold=bold)
    r5 = paragraph.add_run()
    r5._element.append(_el("w:fldChar", **{"w:fldCharType": "end"}))


SETTINGS_ORDER = [
    "w:writeProtection", "w:view", "w:zoom", "w:removePersonalInformation",
    "w:doNotDisplayPageBoundaries", "w:displayBackgroundShape",
    "w:printPostScriptOverText", "w:printFractionalCharacterWidth", "w:printFormsData",
    "w:embedTrueTypeFonts", "w:embedSystemFonts", "w:saveSubsetFonts", "w:saveFormsData",
    "w:mirrorMargins", "w:alignBordersAndEdges", "w:bordersDoNotSurroundHeader",
    "w:bordersDoNotSurroundFooter", "w:gutterAtTop", "w:hideSpellingErrors",
    "w:hideGrammaticalErrors", "w:activeWritingStyle", "w:proofState", "w:formsDesign",
    "w:attachedTemplate", "w:linkStyles", "w:stylePaneFormatFilter",
    "w:stylePaneSortMethod", "w:documentType", "w:mailMerge", "w:revisionView",
    "w:trackChanges", "w:doNotTrackMoves", "w:doNotTrackFormatting",
    "w:documentProtection", "w:autoFormatOverride", "w:styleLockTheme",
    "w:styleLockQFSet", "w:defaultTabStop", "w:autoHyphenation",
    "w:consecutiveHyphenLimit", "w:hyphenationZone", "w:doNotHyphenateCaps",
    "w:showEnvelope", "w:summaryLength", "w:clickAndTypeStyle", "w:defaultTableStyle",
    "w:evenAndOddHeaders", "w:bookFoldRevPrinting", "w:bookFoldPrinting",
    "w:bookFoldPrintingSheets", "w:drawingGridHorizontalSpacing",
    "w:drawingGridVerticalSpacing", "w:displayHorizontalDrawingGridEvery",
    "w:displayVerticalDrawingGridEvery", "w:doNotUseMarginsForDrawingGridOrigin",
    "w:drawingGridHorizontalOrigin", "w:drawingGridVerticalOrigin",
    "w:doNotShadeFormData", "w:noPunctuationKerning", "w:characterSpacingControl",
    "w:printTwoOnOne", "w:strictFirstAndLastChars", "w:noLineBreaksAfter",
    "w:noLineBreaksBefore", "w:savePreviewPicture", "w:doNotValidateAgainstSchema",
    "w:saveInvalidXml", "w:ignoreMixedContent", "w:alwaysShowPlaceholderText",
    "w:doNotDemarcateInvalidXml", "w:saveXmlDataOnly", "w:useXSLTWhenSaving",
    "w:saveThroughXslt", "w:showXMLTags", "w:alwaysMergeEmptyNamespace",
    "w:updateFields", "w:hdrShapeDefaults", "w:footnotePr", "w:endnotePr", "w:compat",
    "w:docVars", "w:rsids", "w:mathPr", "w:themeFontLang", "w:clrSchemeMapping",
    "w:doNotIncludeSubdocsInStats", "w:doNotAutoCompressPictures", "w:forceUpgrade",
    "w:captions", "w:readModeInkLockDown", "w:smartTagType", "w:schemaLibrary",
    "w:shapeDefaults", "w:doNotEmbedSmartTags", "w:decimalSymbol", "w:listSeparator",
]


def reorder_settings(document):
    s = document.settings.element
    children = list(s)
    def key(el):
        tag = "w:" + el.tag.split("}")[-1]
        if tag.startswith("w14:") or el.tag.startswith("{http://schemas.microsoft.com"):
            return len(SETTINGS_ORDER) + 1
        return SETTINGS_ORDER.index(tag) if tag in SETTINGS_ORDER else len(SETTINGS_ORDER)
    children.sort(key=key)
    for c in list(s):
        s.remove(c)
    for c in children:
        s.append(c)


# ---------------------------------------------------------------- document set-up
def build_styles(document):
    st = document.styles
    normal = st["Normal"]
    normal.font.name = ARABIC_FONT
    normal.font.size = Pt(13)
    rPr = normal.element.get_or_add_rPr()
    insert_ordered(rPr, _el("w:rFonts", **{"w:ascii": ARABIC_FONT, "w:hAnsi": ARABIC_FONT,
                                           "w:cs": ARABIC_FONT, "w:eastAsia": ARABIC_FONT}),
                   RPR_ORDER)
    insert_ordered(rPr, _el("w:szCs", **{"w:val": "26"}), RPR_ORDER)
    insert_ordered(rPr, _el("w:rtl", **{"w:val": "1"}), RPR_ORDER)
    insert_ordered(rPr, _el("w:lang", **{"w:bidi": "ar-SA"}), RPR_ORDER)
    insert_ordered(rPr, _el("w:kern", **{"w:val": "28"}), RPR_ORDER)
    pPr = normal.element.get_or_add_pPr()
    insert_ordered(pPr, _el("w:bidi", **{"w:val": "1"}), PPR_ORDER)
    insert_ordered(pPr, _el("w:widowControl", **{"w:val": "1"}), PPR_ORDER)
    insert_ordered(pPr, _el("w:jc", **{"w:val": "both"}), PPR_ORDER)
    insert_ordered(pPr, _el("w:spacing", **{"w:line": "312", "w:lineRule": "auto",
                                            "w:after": "0", "w:before": "0"}), PPR_ORDER)
    insert_ordered(pPr, _el("w:ind", **{"w:firstLine": "255"}), PPR_ORDER)

    for name, size, before, after in (("Heading 1", 23, 0, 10),
                                      ("Heading 2", 13, 6, 18),
                                      ("Heading 3", 12, 10, 6)):
        style = st[name]
        style.font.name = ARABIC_FONT
        style.font.size = Pt(size)
        style.font.bold = name != "Heading 2"
        style.font.italic = name == "Heading 2"
        style.font.color.rgb = INK if name != "Heading 2" else INK_SOFT
        srPr = style.element.get_or_add_rPr()
        insert_ordered(srPr, _el("w:rFonts", **{"w:ascii": ARABIC_FONT, "w:hAnsi": ARABIC_FONT,
                                                "w:cs": ARABIC_FONT}), RPR_ORDER)
        insert_ordered(srPr, _el("w:szCs", **{"w:val": str(size * 2)}), RPR_ORDER)
        insert_ordered(srPr, _el("w:rtl", **{"w:val": "1"}), RPR_ORDER)
        insert_ordered(srPr, _el("w:bCs", **{"w:val": "1" if name != "Heading 2" else "0"}),
                       RPR_ORDER)
        insert_ordered(srPr, _el("w:iCs", **{"w:val": "1" if name == "Heading 2" else "0"}),
                       RPR_ORDER)
        spPr = style.element.get_or_add_pPr()
        insert_ordered(spPr, _el("w:bidi", **{"w:val": "1"}), PPR_ORDER)
        insert_ordered(spPr, _el("w:jc", **{"w:val": "center"}), PPR_ORDER)
        insert_ordered(spPr, _el("w:spacing", **{"w:before": str(before * 20),
                                                 "w:after": str(after * 20),
                                                 "w:line": "288", "w:lineRule": "auto"}),
                       PPR_ORDER)
        insert_ordered(spPr, _el("w:keepNext", **{"w:val": "1"}), PPR_ORDER)
        insert_ordered(spPr, _el("w:keepLines", **{"w:val": "1"}), PPR_ORDER)
        insert_ordered(spPr, _el("w:ind", **{"w:firstLine": "0"}), PPR_ORDER)
        if name == "Heading 1":
            insert_ordered(spPr, _el("w:outlineLvl", **{"w:val": "0"}), PPR_ORDER)
        elif name == "Heading 2":
            insert_ordered(spPr, _el("w:outlineLvl", **{"w:val": "1"}), PPR_ORDER)
        else:
            insert_ordered(spPr, _el("w:outlineLvl", **{"w:val": "2"}), PPR_ORDER)

    # نمط الفهرس
    for lvl, (size, ind) in enumerate(((12.5, 0), (11, 340), (10.5, 680)), start=1):
        name = f"TOC {lvl}"
        try:
            style = st[name]
        except KeyError:
            continue
        style.font.size = Pt(size)
        trPr = style.element.get_or_add_rPr()
        insert_ordered(trPr, _el("w:rFonts", **{"w:cs": ARABIC_FONT, "w:ascii": ARABIC_FONT,
                                                "w:hAnsi": ARABIC_FONT}), RPR_ORDER)
        insert_ordered(trPr, _el("w:rtl", **{"w:val": "1"}), RPR_ORDER)
        insert_ordered(trPr, _el("w:szCs", **{"w:val": str(int(size * 2))}), RPR_ORDER)


def setup_settings(document):
    settings = document.settings.element
    insert_ordered(settings, _el("w:evenAndOddHeaders"), ["w:zoom", "w:evenAndOddHeaders"])
    settings.append(_el("w:mirrorMargins"))
    settings.append(_el("w:autoHyphenation", **{"w:val": "0"}))
    settings.append(_el("w:updateFields", **{"w:val": "true"}))


def setup_section(section, first_section=False):
    section.page_width = Mm(148)
    section.page_height = Mm(210)
    section.top_margin = Mm(17)
    section.bottom_margin = Mm(18)
    section.left_margin = Mm(15)
    section.right_margin = Mm(20)          # الهامش الداخلي
    section.gutter = Mm(0)
    section.header_distance = Mm(9)
    section.footer_distance = Mm(9)
    sectPr = section._sectPr
    insert_ordered(sectPr, _el("w:bidi", **{"w:val": "1"}), SECTPR_ORDER)
    insert_ordered(sectPr, _el("w:rtlGutter", **{"w:val": "1"}), SECTPR_ORDER)
    insert_ordered(sectPr, _el("w:docGrid", **{"w:linePitch": "360"}), SECTPR_ORDER)
    if sectPr.find(qn("w:cols")) is None:
        insert_ordered(sectPr, _el("w:cols", **{"w:space": "425"}), SECTPR_ORDER)


def set_page_numbering(section, fmt="decimal", start=None):
    sectPr = section._sectPr
    pg = sectPr.find(qn("w:pgNumType"))
    if pg is not None:
        sectPr.remove(pg)
    pg = _el("w:pgNumType", **{"w:fmt": fmt})
    if start is not None:
        pg.set(qn("w:start"), str(start))
    insert_ordered(sectPr, pg, SECTPR_ORDER)


def header_paragraph(section, which="odd"):
    if which == "odd":
        header = section.header
    else:
        header = section.even_page_header
    header.is_linked_to_previous = False
    p = header.paragraphs[0]
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    return p


def build_headers_footers(section, book_title="تاريخ حياتي", first_in_section=True):
    # رأس الصفحة: عنوان الكتاب في الصفحات الزوجية، اسم الفصل في الفردية
    hp = header_paragraph(section, "odd")
    hp.text = ""
    paragraph_rtl(hp, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, after=0, indent_first=0)
    add_field(hp, r'STYLEREF "Heading 1" \* MERGEFORMAT', "—", size=8, color=GREY)
    bottom_border(hp, sz=4, space=4)

    he = header_paragraph(section, "even")
    he.text = ""
    paragraph_rtl(he, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, after=0, indent_first=0)
    r = he.add_run("تاريخ حياتي")
    set_run_rtl(r, size=8, color=GREY, spacing_pt=1.2)
    bottom_border(he, sz=4, space=4)

    fp = section.footer
    fp.is_linked_to_previous = False
    p = fp.paragraphs[0]
    p.text = ""
    paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, after=0, indent_first=0)
    add_field(p, "PAGE", "1", size=9, color=INK_SOFT)



def content_sort_key(fname):
    """ترتيب ملفات المحتوى: الأرقام ثمّ المجلّد ثمّ تسلسل المقاطع (a..z ثمّ aa..az ثمّ ba..)."""
    m = re.match(r"12_t3_([a-z]+)\.md$", fname)
    if m:
        s = m.group(1)
        v = (ord(s[0]) - 96) if len(s) == 1 else 26 * (ord(s[0]) - 96) + (ord(s[1]) - 96)
        return "12_t3_%04d" % v
    return fname


# ---------------------------------------------------------------- content
def load_blocks():
    """يقرأ كل الأجزاء بالترتيب ويدمج الفقرات المقطوعة على حدود الملفات."""
    files = sorted((f for f in os.listdir(CONTENT_DIR) if f.endswith(".md")), key=content_sort_key)
    blocks = []          # (kind, text)
    for fname in files:
        with open(os.path.join(CONTENT_DIR, fname), encoding="utf-8") as fh:
            raw = fh.read()
        for chunk in [b.strip() for b in raw.split("\n\n") if b.strip()]:
            first = chunk.split("\n")[0]
            if first.startswith("# "):
                kind, text = "chapter", first[2:].strip()
            elif first.startswith("## "):
                kind, text = "subtitle", first[3:].strip()
            elif first.startswith("### "):
                kind, text = "section", first[4:].strip()
            elif first.startswith("> "):
                kind, text = "quote", " ".join(l[2:].strip() for l in chunk.split("\n"))
            elif first.startswith("[ص."):
                kind, text = "folio", first.strip()
            elif first.strip() == "---":
                kind, text = "ornament", ""
            else:
                kind, text = "para", " ".join(l.strip() for l in chunk.split("\n"))
            blocks.append([kind, text])

    # دمج الفقرات المتّصلة عبر حدود الملفات (مع تجاوز علامات الصفحات البينية)
    merged = []
    i = 0
    while i < len(blocks):
        kind, text = blocks[i]
        if kind == "para":
            while True:
                stripped = re.sub(r"\^\[[^\]]*\]\s*$", "", text).strip()
                if not stripped or re.search(r"[.!؟:»…\]]$", stripped):
                    break
                # ابحث عن الفقرة التالية متجاوزًا علامات الصفحات والفواصل
                j = i + 1
                skipped = 0
                while j < len(blocks) and blocks[j][0] in ("folio", "ornament"):
                    j += 1
                    skipped += 1
                if j < len(blocks) and blocks[j][0] == "para":
                    blocks[j][1] = blocks[j][1].lstrip("…").lstrip()
                    text = text.rstrip() + " " + blocks[j][1]
                    del blocks[i + 1:j + 1]
                else:
                    break
            if merged:
                text = text.lstrip("…").strip()
        merged.append([kind, text])
        i += 1
    return merged


FOOTNOTE_RE = re.compile(r"\^\[(.*?)\]")


def add_marked_paragraph(document, text, fm, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
                         size=13, italic=False, indent=0.9, line=21.5, before=0, after=0):
    p = document.add_paragraph()
    paragraph_rtl(p, align=align, line=line, before=before, after=after,
                  indent_first=indent)
    pos = 0
    for m in FOOTNOTE_RE.finditer(text):
        chunk = text[pos:m.start()]
        if chunk:
            r = p.add_run(chunk)
            set_run_rtl(r, size=size, italic=italic)
        fm.add(p, m.group(1))
        pos = m.end()
    rest = text[pos:]
    if rest:
        r = p.add_run(rest)
        set_run_rtl(r, size=size, italic=italic)
    return p


def ornament(document, char="❖", size=12, after=12, before=12, color=GREY):
    p = document.add_paragraph()
    paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0,
                  after=after, before=before, indent_first=0)
    r = p.add_run(char)
    set_run_rtl(r, size=size, color=color)
    return p


def centered(document, text, size, bold=False, italic=False, color=INK,
             before=0, after=8, line=1.2, spacing_pt=None):
    p = document.add_paragraph()
    paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=line,
                  before=before, after=after, indent_first=0)
    r = p.add_run(text)
    set_run_rtl(r, size=size, bold=bold, italic=italic, color=color, spacing_pt=spacing_pt)
    return p


def thin_rule(document, pct=34, sz=6, color=RULE_GREY, before=6, after=6):
    p = document.add_paragraph()
    paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0,
                  before=before, after=after, indent_first=0)
    pPr = p._element.get_or_add_pPr()
    bdr = _el("w:pBdr")
    bdr.append(_el("w:bottom", **{"w:val": "single", "w:sz": str(sz),
                                  "w:space": "1", "w:color": color}))
    insert_ordered(pPr, bdr, PPR_ORDER)
    p.paragraph_format.right_indent = Cm(6.0 * pct / 100)
    p.paragraph_format.left_indent = Cm(6.0 * pct / 100)


def page_break(document):
    p = document.add_paragraph()
    paragraph_rtl(p, spacing=1.0, after=0, indent_first=0)
    p.add_run().add_break(WD_BREAK.PAGE)


# ---------------------------------------------------------------- front matter
def build_half_title(document):
    for _ in range(3):
        ornament(document, "·", size=10, after=0, before=0)
    p = document.add_paragraph()
    paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=60, after=0,
                  indent_first=0)
    r = p.add_run("تاريخ حياتي")
    set_run_rtl(r, size=20, color=INK_SOFT, spacing_pt=2.5)


def build_title_page(document):
    page_break(document)
    for _ in range(2):
        ornament(document, "·", size=10, after=0, before=0)
    p = document.add_paragraph()
    paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=40, after=0,
                  indent_first=0)
    r = p.add_run("جاكومو كازانوفا")
    set_run_rtl(r, size=15, color=INK_SOFT, spacing_pt=1.6)

    p = document.add_paragraph()
    paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=16, after=0,
                  indent_first=0)
    r = p.add_run("تاريخ حياتي")
    set_run_rtl(r, size=34, bold=True, color=INK, spacing_pt=1.5)

    thin_rule(document, pct=26, sz=8, before=10, after=10)

    centered(document, "المجلّد الأوّل", 15, color=INK_SOFT, after=2, spacing_pt=1.4)
    centered(document, "ويليه مطلع المجلّد الثاني", 9.5, italic=True, color=GREY, after=0)
    centered(document, "مذكّرات كتبها المؤلف بالفرنسية سنة ١٧٩٧", 10.5,
             italic=True, color=GREY, after=0)

    p = document.add_paragraph()
    paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=150, after=0,
                  indent_first=0)
    r = p.add_run("ترجمة عربية كاملة عن النصّ الفرنسي")
    set_run_rtl(r, size=10.5, color=INK_SOFT, spacing_pt=0.8)

    p = document.add_paragraph()
    paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=4, after=0,
                  indent_first=0)
    r = p.add_run("دار النشر — طبعة رقميّة")
    set_run_rtl(r, size=9.5, color=GREY, spacing_pt=0.6)


def build_epigraph_page(document):
    page_break(document)
    p = document.add_paragraph()
    paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=70, after=0,
                  indent_first=0)
    r = p.add_run("«حياتي هي مادّتي، ومادّتي هي حياتي»")
    set_run_rtl(r, size=15, italic=True, color=INK_SOFT, spacing_pt=0.6)

    p = document.add_paragraph()
    paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=10, after=0,
                  indent_first=0)
    r = p.add_run("جاكومو كازانوفا — تصدير المؤلف، ١٧٩٧")
    set_run_rtl(r, size=9, color=GREY, spacing_pt=0.6)


def build_copyright_page(document):
    page_break(document)
    p = document.add_paragraph()
    paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=6, after=10,
                  indent_first=0)
    r = p.add_run("بيانات الطبعة")
    set_run_rtl(r, size=12, bold=True, spacing_pt=0.8)
    thin_rule(document, pct=18, before=0, after=14)

    rows = [
        ("العنوان", "تاريخ حياتي — المجلّد الأوّل"),
        ("المؤلف", "جاكومو جيرولامو كازانوفا دي سينغالت (١٧٢٥–١٧٩٨)"),
        ("العنوان الأصلي", "Histoire de ma vie"),
        ("اللغة الأصلية", "الفرنسية"),
        ("النصّ المصدر", "نسخة المخطوط الفرنسي المُصوَّرة، ص١–٢٤٣ (المجلّد الأوّل)"),
        ("الترجمة", "ترجمة عربية كاملة غير مختصرة"),
        ("الإخراج", "مقاس A5، هوامش متقابلة، نسخة Word جاهزة للطباعة على الوجهين"),
        ("الخطّ", "Amiri (يُستحسن تثبيته في الجهاز قبل فتح الملفّ)"),
        ("السنة", "٢٠٢٦"),
    ]
    for label, value in rows:
        p = document.add_paragraph()
        paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.RIGHT, spacing=1.15, after=5,
                      indent_first=0)
        r1 = p.add_run(label + "  ")
        set_run_rtl(r1, size=10, bold=True, color=INK)
        r2 = p.add_run(value)
        set_run_rtl(r2, size=10, color=INK_SOFT)


def build_edition_note(document):
    page_break(document)
    p = document.add_paragraph()
    paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=4, after=12,
                  indent_first=0)
    r = p.add_run("ملاحظة حول هذه الطبعة")
    set_run_rtl(r, size=15, bold=True)
    thin_rule(document, pct=24, before=0, after=16)

    paras = [
        "هذا المجلّد ترجمةٌ عربية كاملة لنصّ كازانوفا الفرنسي كما ورد في المخطوط، "
        "من غير اختصار ولا تلخيص. وقد قُسّم تبعًا لتقسيم المؤلف نفسه إلى عشرة فصول، "
        "افتُتحت بتصدير المترجم ثم بتصدير المؤلف الذي كتبه سنة ١٧٩٧ وهو في الثانية والسبعين.",
        "نصّ المجلّد الثاني منقولٌ عن نسخةٍ مصحَّحةٍ للمخطوط نُشرت في «المكتبة الرقمية "
        "الرومندية»، ولم يُنقل منها إلا المتن. والمواضع الجنسية في المجلّدين تُنقل صريحةً "
        "كما في الأصل، من غير تلطيف ولا حذف، لأن الأمانة تقتضي ذلك، ولأن صراحة كازانوفا "
        "جزءٌ من صنعته الساخرة لا زيادةً من المترجم.",
        "العلامات الصغيرة المسبوقة بـ«ص.» والمكتوبة بخطّ رماديّ على هوامش النصّ تُشير "
        "إلى موضع الصفحة في الأصل المخطوط (ر = الوجه الأوّل، ظ = الوجه الثاني)، "
        "ليتمكّن القارئ والباحث من الرجوع إلى الأصل متى شاء.",
        "اعتمدتُ في المواضع الغامضة أو المُبهمة من المخطوط على السياق، وأشرتُ في الحواشي "
        "إلى الأعلام والأماكن والمصطلحات التي تحتاج إلى تعريف: الكردينالات والبابوات، "
        "وأسماء الأسر البندقية والرومانية، والألقاب الإكليريكية، والعُملان، والعربات، "
        "والأزياء. ولم أُقحم في الحواشي شيئًا من ملاحظات النُسّاخ الأجانب على المخطوط.",
        "الأبيات والاقتباسات اللاتينية والإيطالية والفرنسية أُبقيت في مواضعها من النصّ "
        "كما كتبها المؤلف، لأنها جزء من نسيج الحكاية، وشرحتُ معناها في الحاشية عند الحاجة.",
        "وقد روعي في الإخراج أن يكون الكتاب كتابًا: صفحة عنوان، وصفحة بيانات، وفهرس، "
        "ورؤوس صفحات تحمل اسم الفصل، وأرقام صفحات في الأسفل، وهوامش داخلية أوسع من "
        "الخارجية لتُلائم التجليد والطباعة على الوجهين، وفواصل بصرية بين الفصول.",
    ]
    for i, t in enumerate(paras):
        add_marked_paragraph(document, t, _REAL_FM, size=11.5, indent=0.8, line=20, after=6)


class _DummyFM:
    @staticmethod
    def add(*a, **k):
        return None


def build_toc(document):
    page_break(document)
    p = document.add_paragraph()
    paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=4, after=8,
                  indent_first=0)
    r = p.add_run("فهرس المحتويات")
    set_run_rtl(r, size=18, bold=True, spacing_pt=1.0)
    thin_rule(document, pct=22, before=0, after=16)

    p = document.add_paragraph()
    paragraph_rtl(p, spacing=1.0, after=0, indent_first=0)
    add_field(p, r'TOC \o "1-2" \h \z \u', "", size=12)

    p = document.add_paragraph()
    paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=26, after=0,
                  indent_first=0)
    r = p.add_run("(لتحديث الفهرس وأرقام صفحاته: اضغط Ctrl+A ثم F9)")
    set_run_rtl(r, size=8.5, color=GREY)


# ---------------------------------------------------------------- body
def render_chapter_opener(document, title, subtitle=None, page_break=True):
    # زخرفة افتتاح الفصل + فاصل صفحة
    p = document.add_paragraph()
    paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=34, after=0,
                  indent_first=0, keep_next=True)
    if page_break:
        pPr = p._element.get_or_add_pPr()
        insert_ordered(pPr, _el("w:pageBreakBefore", **{"w:val": "1"}), PPR_ORDER)
    r = p.add_run("❖")
    set_run_rtl(r, size=13, color=GREY)

    # عنوان الفصل بنمط Heading 1 (يدخل الفهرس ورؤوس الصفحات)
    hp = document.add_paragraph(style="Heading 1")
    paragraph_rtl(hp, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=14, after=6,
                  indent_first=0, keep_next=True)
    r = hp.add_run(title)
    set_run_rtl(r, size=23, bold=True, color=INK, spacing_pt=1.2)

    thin_rule(document, pct=30, sz=8, before=2, after=10)

    if subtitle:
        sp = document.add_paragraph(style="Heading 2")
        paragraph_rtl(sp, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.15, before=0, after=16,
                      indent_first=0, keep_next=True)
        pos = 0
        for m in FOOTNOTE_RE.finditer(subtitle):
            chunk = subtitle[pos:m.start()]
            if chunk:
                rr = sp.add_run(chunk)
                set_run_rtl(rr, size=10.5, italic=True, color=INK_SOFT)
            fm_add(sp, m.group(1))
            pos = m.end()
        rest = subtitle[pos:]
        if rest:
            rr = sp.add_run(rest)
            set_run_rtl(rr, size=10.5, italic=True, color=INK_SOFT)
    else:
        p = document.add_paragraph()
        paragraph_rtl(p, spacing=1.0, before=0, after=2, indent_first=0)


def fm_add(paragraph, text):
    _REAL_FM.add(paragraph, text)


def _is_foreign(text):
    """هل الفقرة اقتباس بلغة أجنبية (لاتينية/إيطالية/فرنسية)؟"""
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return False
    latin = sum(1 for c in letters if "a" <= c.lower() <= "z")
    return latin / len(letters) > 0.6 and len(text) < 220 and "\n" not in text


def render_body(document):
    blocks = load_blocks()
    # عنوان الفصل يُتبع بعنوان فرعي إن وُجد
    i = 0
    chapters_seen = 0
    first_para_after_chapter = False
    while i < len(blocks):
        kind, text = blocks[i]
        if kind == "chapter":
            sub = None
            if i + 1 < len(blocks) and blocks[i + 1][0] == "subtitle":
                sub = blocks[i + 1][1]
                i += 1
            render_chapter_opener(document, text, sub, page_break=chapters_seen > 0)
            chapters_seen += 1
            first_para_after_chapter = True
        elif kind == "section":
            p = document.add_paragraph()
            paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0,
                          before=14, after=8, indent_first=0, keep_next=True)
            r = p.add_run(text)
            set_run_rtl(r, size=14, bold=True, color=INK)
        elif kind == "folio":
            p = document.add_paragraph()
            paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.LEFT, spacing=1.0,
                          before=6, after=2, indent_first=0)
            r = p.add_run(text)
            set_run_rtl(r, size=7.5, color=RGBColor(0x99, 0x99, 0x99), spacing_pt=0.4)
        elif kind == "ornament":
            ornament(document, "❖", size=11, before=10, after=10)
        elif text and _is_foreign(text):
            add_marked_paragraph(document, text, _REAL_FM,
                                 align=WD_ALIGN_PARAGRAPH.CENTER, size=10.5, italic=True,
                                 indent=0, line=16, before=4, after=8)
        elif kind == "quote":
            add_marked_paragraph(document, text, _REAL_FM,
                                 align=WD_ALIGN_PARAGRAPH.CENTER, size=11.5, italic=True,
                                 indent=0, line=19, before=4, after=8)
        else:
            if first_para_after_chapter:
                # فقرة الافتتاح: بلا إزاحة، بحرف أكبر قليلًا
                add_marked_paragraph(document, text, _REAL_FM, size=13.5,
                                     indent=0, line=22)
                first_para_after_chapter = False
            else:
                add_marked_paragraph(document, text, _REAL_FM, size=13, indent=0.9,
                                     line=21.5)
        i += 1


# ---------------------------------------------------------------- back matter
INDEX_ENTRIES = [
    ("أكّوافيفا، ترويانو (الكردينال)", "كردينال إسباني مقيم في رومة، أخذ كازانوفا في خدمته "
     "وأحاطه برعايته، ثم اضطرّ إلى إبعاده عن رومة."),
    ("أنجليكا", "فتاة رومانية تعرّف عليها المؤلف في نزهة تيفولي، وأُخت دون لوكريتزيا."),
    ("أوريو، مدام", "أرملة نبيلة بندقية من معارف أسرة كازانوفا."),
    ("بافّو، جورجيو", "شاعر بندقيّ من أصدقاء البيت، اشتهر بأشعاره المُجّانية، وكان من "
     "أوائل من نبّهوا موهبة الصبي."),
    ("بارباروتشا (دالاكّوا)", "فتاة رومانية تعلّمها الفرنسية، وكانت سبب «مصيبة» المؤلف "
     "التي كُلّف بسببها بمغادرة رومة."),
    ("برنار، الأبّ", "راهب فرنسي ساعد كازانوفا في أنكونة (الفصل الثامن)."),
    ("بندكت الرابع عشر", "بروسبيرو لامبيرتيني، بابا رومة من ١٧٤٠ إلى ١٧٥٨، رجل قانون "
     "واسع الاطّلاع، عُرف بحضور البديهة وحبّ النُّكات."),
    ("بونافيدي، الكونت", "نبيل بندقيّ أُوقف في عهد مجلس العشرة (الفصل السابع)."),
    ("بونفال، عثمان", "ضابط فرنسي اعتنق الإسلام وارتقى في الدولة العثمانية، كتب إليه "
     "البابا مع المؤلف."),
    ("بيتّين", "امرأة بندقية من شخصيات شباب المؤلف (الفصل الثالث)."),
    ("تِستاتشيو", "رفيق روماني للمؤلف في أيامه الأولى في خدمة الكردينال."),
    ("تينتوريتّا", "جاكوبو روبوستي، مصوّر بندقيّ كبير (١٥١٨–١٥٩٤)."),
    ("جيورجي، الأبّ", "راهب ومربٍّ، من مُعلّمي المؤلف في رومة، عارف بأسرار المدينة."),
    ("الحكيم (Sage)", "لقب كبار القضاة في البندقية، ومنهم «حكيم الحرب» صاحب الاختصاص "
     "في شؤون الحصن والسجون."),
    ("غاما، الأبّ", "مُعلّم اللغة الفرنسية للمؤلف في رومة، وصديقه وناصحه."),
    ("غريماني", "أسرة بندقية نبيلة، أصحاب مسرح سان صموئيل الذي ابتدأت فيه حياة "
     "كازانوفا المسرحية."),
    ("غوتزي، الدكتور", "طبيب في بادوفا أُودع عنده الصبي، وهو والد الأديب غاسبّارو غوتزي."),
    ("غوتزي، غاسبّارو", "أديب بندقيّ، ابن الدكتور غوتزي، لازم كازانوفا في صباه."),
    ("كارافّا، دون ليليو", "نبيل نابوليّ من معارف المؤلف (الفصل التاسع)."),
    ("كازانوفا، دون أنطونيو", "من أقارب المؤلف في نابولي، استقبله في أول وصوله إليها."),
    ("كازانوفا، زانيتّا (فارّوسي)", "أمّ المؤلف، ممثلة بندقية، كانت في وارسو حين "
     "رحل ابنها إلى رومة."),
    ("لوكريتزيا، دون", "سيدة رومانية من شخصيات الفصل العاشر، أُخت أنجليكا."),
    ("ماليبييرو، أندريا", "سيناتور بندقيّ، حامي كازانوفا الشابّ وواسطته عند أشراف "
     "البندقية."),
    ("مارزيا", "من أوائل معرفاته العاطفية في البندقية."),
    ("نتات (نانات) ومارتون", "الأختان اللتان عاش معهما ليلة الفصل الخامس."),
    ("إيمر، تيريز", "فتاة فرنسية الأصل نشأت في البندقية، مغنية وممثلة، وكانت أول "
     "حبّ كبير للمؤلف."),
    ("راتزيتّا", "من مُخبري الشرطة في البندقية، دبّر الإيقاع بالمؤلف في الحصن."),
    ("ساليتشيتّي", "من معارف المؤلف في نابولي ورومة."),
    ("دا لِتْزه", "سفير البندقية في رومة، زوّد المؤلف برسائل توصية."),
    ("مونتي كافالّو", "مقرّ البابا في رومة، وفيه استُقبل المؤلف استقبالًا خاصًّا."),
    ("فيلا ميديتشي", "أحد أشهر بساتين رومة، على تلّ بينتا، كان متنزّه الأجانب."),
    ("الكادوسيوس", "صولجان عطارد، رمز التجارة والسِفارة في الأساطير القديمة، نقشته "
     "الماركيزة على وجه الخاتم."),
]


def build_index(document):
    p = document.add_paragraph()
    paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=30, after=10,
                  indent_first=0, keep_next=True)
    r = p.add_run("دليل الأعلام")
    set_run_rtl(r, size=20, bold=True, spacing_pt=1.2)
    thin_rule(document, pct=24, before=0, after=16)
    centered(document, "أسماء الشخصيات والأماكن والرموز التي يتكرّر ذكرها في المجلّد",
             9.5, italic=True, color=GREY, after=16)

    for name, desc in INDEX_ENTRIES:
        p = document.add_paragraph()
        paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line=17, after=5,
                      indent_first=0)
        r1 = p.add_run(name)
        set_run_rtl(r1, size=10.5, bold=True, color=INK)
        r2 = p.add_run(" — " + desc)
        set_run_rtl(r2, size=10, color=INK_SOFT)


def build_end_page(document):
    page_break(document)
    p = document.add_paragraph()
    paragraph_rtl(p, align=WD_ALIGN_PARAGRAPH.CENTER, spacing=1.0, before=170, after=0,
                  indent_first=0)
    r = p.add_run("❖")
    set_run_rtl(r, size=14, color=GREY)
    centered(document, "إلى هنا ينتهي المُنجَز من الترجمة", 13, color=INK_SOFT, before=10,
             after=0, spacing_pt=1.4)
    centered(document, "ويُستأنف المجلّد الثاني في الأجزاء التالية",
             9.5, italic=True, color=GREY, before=6)
    centered(document, "كانون الأول ٢٠٢٦", 9, color=GREY, before=14)


# ---------------------------------------------------------------- build
_REAL_FM = None


def build():
    global _REAL_FM
    document = Document()
    build_styles(document)
    setup_settings(document)

    props = document.core_properties
    props.title = "تاريخ حياتي — المجلّد الأول"
    props.subject = "مذكّرات جاكومو كازانوفا"
    props.author = "جاكومو كازانوفا"
    props.language = "ar"
    props.keywords = "كازانوفا، مذكّرات، القرن الثامن عشر، ترجمة عربية"
    props.comments = "ترجمة عربية كاملة عن النصّ الفرنسي — إخراج كتابي A5"

    fm = FootnoteManager(document)
    _REAL_FM = fm

    # ---- القسم الأول: المادّة التمهيدية (ترقيم لاتيني صغير)
    sec1 = document.sections[0]
    setup_section(sec1, first_section=True)
    set_page_numbering(sec1, fmt="lowerRoman", start=1)
    sec1.different_first_page_header_footer = True

    build_half_title(document)
    build_title_page(document)
    build_copyright_page(document)
    build_epigraph_page(document)
    build_edition_note(document)
    build_toc(document)

    # ---- القسم الثاني: المتن
    sec2 = document.add_section(WD_SECTION.ODD_PAGE)
    setup_section(sec2)
    set_page_numbering(sec2, fmt="decimal", start=1)
    build_headers_footers(sec2)
    render_body(document)

    # ---- القسم الثالث: الملاحق
    sec3 = document.add_section(WD_SECTION.ODD_PAGE)
    setup_section(sec3)
    set_page_numbering(sec3, fmt="decimal")
    build_headers_footers(sec3)
    build_index(document)
    build_end_page(document)

    reorder_settings(document)
    fm.attach()
    os.makedirs(OUT_DIR, exist_ok=True)
    document.save(OUT_PATH)
    # نسخة موازية في جذر المشروع للتوافق مع الروابط القديمة
    document.save(os.path.join(ROOT, "Casanova_Histoire_de_ma_vie_Tome_1_AR.docx"))

    words = 0
    for f in sorted(os.listdir(CONTENT_DIR), key=content_sort_key):
        if f.endswith(".md"):
            words += len(open(os.path.join(CONTENT_DIR, f), encoding="utf-8").read().split())
    print("saved:", OUT_PATH, "| footnotes:", len(fm.items), "| words:", words)


if __name__ == "__main__":
    build()
