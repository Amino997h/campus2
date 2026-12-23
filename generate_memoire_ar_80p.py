# -*- coding: utf-8 -*-
"""
Generator for the 80-page Arabic Graduation Thesis (Mémoire - Arrêté 1275)
for the Campus project (campus2).
Produces: /home/antigravity/campus/Campus_Memoire_AR_80p.docx
"""

import docx
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

# Color Palette (Campus Brand)
NAVY = RGBColor(0x0F, 0x25, 0x47)
PRIMARY = RGBColor(0x1E, 0x4E, 0x8C)
ACCENT = RGBColor(0xE1, 0x1D, 0x48)
DARK_TEXT = RGBColor(0x1F, 0x29, 0x37)
MUTED = RGBColor(0x4B, 0x55, 0x63)

NAVY_HEX = "0F2547"
PRIMARY_HEX = "1E4E8C"
LIGHT_BG_HEX = "F1F5F9"
ALT_ROW_HEX = "F8FAFC"
BORDER_HEX = "CBD5E1"
BOX_BG_HEX = "EFF6FF"
PLACEHOLDER_BG_HEX = "F8FAFC"

FONT_NAME = "Simplified Arabic"


def set_rtl_paragraph(p, align=WD_ALIGN_PARAGRAPH.RIGHT):
    p.alignment = align
    pPr = p._p.get_or_add_pPr()
    bidi = OxmlElement("w:bidi")
    pPr.append(bidi)


def set_run_font(run, size=13, bold=False, italic=False, color=DARK_TEXT, font_name=FONT_NAME):
    run.font.name = font_name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    rFonts.set(qn("w:ascii"), font_name)
    rFonts.set(qn("w:hAnsi"), font_name)
    rFonts.set(qn("w:cs"), font_name)
    rtl = OxmlElement("w:rtl")
    rPr.append(rtl)


def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)


def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_rtl_and_borders(table, border_color=BORDER_HEX):
    tblPr = table._tbl.tblPr
    bidiVisual = OxmlElement("w:bidiVisual")
    tblPr.append(bidiVisual)
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="{border_color}"/>'
        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="{border_color}"/>'
        f'<w:left w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
        f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def add_page_number_field(run):
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls("w"))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run._r.extend([fldChar1, instrText, fldChar2, fldChar3])


def new_page(doc):
    doc.add_page_break()


def add_chapter_banner(doc, label, title):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_rtl_and_borders(tbl, NAVY_HEX)
    cell = tbl.cell(0, 0)
    set_cell_shading(cell, NAVY_HEX)
    set_cell_margins(cell, top=220, bottom=220, left=200, right=200)
    p1 = cell.paragraphs[0]
    set_rtl_paragraph(p1, WD_ALIGN_PARAGRAPH.CENTER)
    r1 = p1.add_run(label)
    set_run_font(r1, size=14, bold=True, color=RGBColor(0x93, 0xC5, 0xFD))
    p2 = cell.add_paragraph()
    set_rtl_paragraph(p2, WD_ALIGN_PARAGRAPH.CENTER)
    p2.paragraph_format.space_before = Pt(4)
    r2 = p2.add_run(title)
    set_run_font(r2, size=20, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(6)


def add_h1(doc, text):
    p = doc.add_paragraph()
    set_rtl_paragraph(p, WD_ALIGN_PARAGRAPH.RIGHT)
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(text)
    set_run_font(r, size=16, bold=True, color=NAVY)
    return p


def add_h2(doc, text):
    p = doc.add_paragraph()
    set_rtl_paragraph(p, WD_ALIGN_PARAGRAPH.RIGHT)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    set_run_font(r, size=14, bold=True, color=PRIMARY)
    return p


def add_body(doc, text, space_after=6):
    p = doc.add_paragraph()
    set_rtl_paragraph(p, WD_ALIGN_PARAGRAPH.JUSTIFY)
    p.paragraph_format.line_spacing = 1.4
    p.paragraph_format.space_after = Pt(space_after)
    r = p.add_run(text)
    set_run_font(r, size=13, color=DARK_TEXT)
    return p


def add_bullet(doc, lead, text):
    p = doc.add_paragraph()
    set_rtl_paragraph(p, WD_ALIGN_PARAGRAPH.RIGHT)
    p.paragraph_format.line_spacing = 1.35
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.right_indent = Cm(0.6)
    r0 = p.add_run("• ")
    set_run_font(r0, size=13, bold=True, color=PRIMARY)
    if lead:
        r1 = p.add_run(lead + " ")
        set_run_font(r1, size=13, bold=True, color=NAVY)
    r2 = p.add_run(text)
    set_run_font(r2, size=13, color=DARK_TEXT)
    return p


def add_callout(doc, title, text, bg_hex=BOX_BG_HEX, border_hex=PRIMARY_HEX):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_rtl_and_borders(tbl, border_hex)
    cell = tbl.cell(0, 0)
    set_cell_shading(cell, bg_hex)
    set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
    p = cell.paragraphs[0]
    set_rtl_paragraph(p, WD_ALIGN_PARAGRAPH.RIGHT)
    rt = p.add_run(title + "\n")
    set_run_font(rt, size=13, bold=True, color=NAVY)
    rb = p.add_run(text)
    set_run_font(rb, size=12, color=DARK_TEXT)
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)


def add_placeholder_box(doc, caption, height_lines=6):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_rtl_and_borders(tbl, "94A3B8")
    cell = tbl.cell(0, 0)
    set_cell_shading(cell, PLACEHOLDER_BG_HEX)
    set_cell_margins(cell, top=180, bottom=180, left=180, right=180)
    p = cell.paragraphs[0]
    set_rtl_paragraph(p, WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run(f"[ مساحة مخصصة لإدراج الشكل / لقطة الشاشة ]\n\n{caption}" + "\n" * max(0, height_lines - 3))
    set_run_font(r, size=12, italic=True, color=MUTED)
    cap = doc.add_paragraph()
    set_rtl_paragraph(cap, WD_ALIGN_PARAGRAPH.CENTER)
    cap.paragraph_format.space_before = Pt(3)
    cap.paragraph_format.space_after = Pt(6)
    rc = cap.add_run(caption)
    set_run_font(rc, size=11, bold=True, color=PRIMARY)


def add_styled_table(doc, headers, rows):
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_rtl_and_borders(tbl)
    # Header
    hdr_cells = tbl.rows[0].cells
    for i, h in enumerate(headers):
        set_cell_shading(hdr_cells[i], NAVY_HEX)
        set_cell_margins(hdr_cells[i], top=90, bottom=90, left=100, right=100)
        p = hdr_cells[i].paragraphs[0]
        set_rtl_paragraph(p, WD_ALIGN_PARAGRAPH.CENTER)
        r = p.add_run(h)
        set_run_font(r, size=12, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
    # Rows
    for r_idx, row in enumerate(rows):
        cells = tbl.rows[r_idx + 1].cells
        bg = ALT_ROW_HEX if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row):
            set_cell_shading(cells[c_idx], bg)
            set_cell_margins(cells[c_idx], top=80, bottom=80, left=100, right=100)
            p = cells[c_idx].paragraphs[0]
            set_rtl_paragraph(p, WD_ALIGN_PARAGRAPH.RIGHT)
            r = p.add_run(str(val))
            set_run_font(r, size=11, bold=(c_idx == 0), color=DARK_TEXT)
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)


def build_memoire(output_path):
    doc = Document()

    # Page setup: A4, 2.2cm margins
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.2)
    section.bottom_margin = Cm(2.2)
    section.left_margin = Cm(2.2)
    section.right_margin = Cm(2.2)
    section.different_first_page_header_footer = True

    # Running Header & Footer (skip first page)
    hdr = section.header
    hp = hdr.paragraphs[0]
    set_rtl_paragraph(hp, WD_ALIGN_PARAGRAPH.CENTER)
    hr = hp.add_run("مذكرة تخرج (قرار 1275 – مؤسسة ناشئة)  |  مشروع Campus")
    set_run_font(hr, size=10, color=MUTED)

    ftr = section.footer
    fp = ftr.paragraphs[0]
    set_rtl_paragraph(fp, WD_ALIGN_PARAGRAPH.CENTER)
    fr1 = fp.add_run("صفحة ")
    set_run_font(fr1, size=10, color=MUTED)
    fr_pg = fp.add_run()
    set_run_font(fr_pg, size=10, bold=True, color=PRIMARY)
    add_page_number_field(fr_pg)

    page_count = 0

    def next_p():
        nonlocal page_count
        if page_count > 0:
            new_page(doc)
        page_count += 1

    # =========================================================================
    # PAGES 1-7: الصفحات التمهيدية (7 صفحات)
    # =========================================================================

    # Page 1: Cover Page
    next_p()
    p = doc.add_paragraph()
    set_rtl_paragraph(p, WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run("الجمهورية الجزائرية الديمقراطية الشعبية\nوزارة التعليم العالي والبحث العلمي\nجامعة [اسم الجامعة]\nكلية [اسم الكلية]  –  قسم الإعلام الآلي")
    set_run_font(r, size=14, bold=True, color=NAVY)
    doc.add_paragraph("\n")
    add_callout(
        doc,
        "مذكرة تخرج لنيل شهادة الماستر / الليسانس",
        "في إطار القرار الوزاري 1275 (شهادة – مؤسسة ناشئة / براءة اختراع)",
        bg_hex=LIGHT_BG_HEX,
        border_hex=NAVY_HEX,
    )
    doc.add_paragraph("\n")
    pt = doc.add_paragraph()
    set_rtl_paragraph(pt, WD_ALIGN_PARAGRAPH.CENTER)
    rt = pt.add_run("Campus\nمنصة التواصل الأكاديمي الذكية الموثّقة\nللطلبة والأساتذة في الجامعات الجزائرية")
    set_run_font(rt, size=24, bold=True, color=PRIMARY)
    doc.add_paragraph("\n\n")
    add_styled_table(
        doc,
        ["إعداد الطالب / الطلبة", "إشراف الأستاذ(ة)", "السنة الجامعية"],
        [["[الاسم واللقب]", "د. [اسم المشرف]", "2026 / 2027"]],
    )
    doc.add_paragraph("\n")
    p_foot = doc.add_paragraph()
    set_rtl_paragraph(p_foot, WD_ALIGN_PARAGRAPH.CENTER)
    rf = p_foot.add_run("أعضاء لجنة المناقشة: [الرئيس]  |  [الممتحن]  |  [المشرف]  |  [ممثل حاضنة الأعمال]")
    set_run_font(rf, size=12, color=MUTED)

    # Page 2: Title & IP Confidentiality Notice
    next_p()
    add_h1(doc, "صفحة العنوان وبيان حماية الملكية الفكرية")
    add_body(
        doc,
        "تُقدَّم هذه المذكرة كجزء من متطلبات نيل الشهادة الجامعية في إطار آلية (شهادة – مؤسسة ناشئة) وفق القرار الوزاري 1275. "
        "تم إعدادها حول المشروع المبتكر Campus الذي يجمع بين الشبكة الاجتماعية الأكاديمية الموثّقة ومساعد الذكاء الاصطناعي "
        "لتحليل المستندات التعليمية (PDF) داخل بيئة جامعية آمنة ومخصّصة للطلبة والأساتذة في الجزائر."
    )
    add_callout(
        doc,
        "إشعار السرية وحماية الملكية الفكرية (Intellectual Property Notice)",
        "حرصاً على حماية الملكية الفكرية للمؤسسة الناشئة وقابليتها للحصول على وسم مشروع مبتكر/مؤسسة ناشئة (Label) "
        "وتسجيل العلامة التجارية لدى المعهد الوطني الجزائري للملكية الصناعية (INAPI)، لا تتضمن هذه المذكرة الشيفرة المصدرية "
        "الداخلية الكاملة، ولا مفاتيح الربط البرمجية، ولا صيغ التوجيه الداخلية (Prompts) لنماذج الذكاء الاصطناعي، "
        "وتكتفي بالوصف الوظيفي، ومخططات التحليل والتصميم (UML)، والمعمارية العامة، والنتائج المعروضة على واجهات المستخدم."
    )

    # Page 3: Dedication & Acknowledgments
    next_p()
    add_h1(doc, "الإهداء")
    add_body(doc, "إلى الوالدين الكريمين اللذين كانا السند الأول والدعاء الدائم طوال مسيرتي الدراسية.")
    add_body(doc, "إلى الإخوة والأخوات والأصدقاء الذين شاركوني شغف التعلم والعمل الجماعي.")
    add_body(doc, "إلى كل طالب وأستاذ يسعى إلى تطوير التعليم العالي وبناء مستقبل رقمي مبتكر في الجزائر.")
    doc.add_paragraph("\n")
    add_h1(doc, "شكر وتقدير")
    add_body(
        doc,
        "أتقدم بخالص الشكر والامتنان إلى الأستاذ(ة) المشرف(ة) على توجيهاته القيمة وملاحظاته البنّاءة طيلة فترة إنجاز هذه المذكرة. "
        "كما أشكر أعضاء لجنة المناقشة الموقرين على قبولهم مناقشة هذا العمل وتقييمه."
    )
    add_body(
        doc,
        "كما لا يفوتني أن أشكر فريق حاضنة الأعمال الجامعية (Incubateur) وجميع الطلبة والأساتذة الذين ساهموا في تقديم الملاحظات "
        "الوظيفية والعملية لتطوير النموذج الأولي (MVP) لمشروع Campus."
    )

    # Page 4: Abstracts (AR / EN / FR)
    next_p()
    add_h1(doc, "الملخص (Abstract / Résumé)")
    add_h2(doc, "الملخص بالعربية")
    add_body(
        doc,
        "يهدف مشروع Campus إلى بناء شبكة اجتماعية أكاديمية موثّقة وموجهة خصيصاً للجامعات الجزائرية، تعالج مشكلتين رئيسيتين: "
        "انتشار المحتوى غير الموثّق في المجموعات العامة، وتشتت الطلبة عند مراجعة المراجع العلمية الطويلة بصيغة PDF. "
        "يوفّر التطبيق نظام توثيق ثنائياً (للطلبة عبر بطاقة الطالب ومنصة PROGRES، وللأساتذة عبر البريد الجامعي .dz)، "
        "مع مساعد ذكاء اصطناعي (Campus AI) يتيح الدردشة المباشرة مع ملفات PDF المرفقة بالمنشورات. "
        "تتناول المذكرة الإطار النظري، التحليل والتصميم باستخدام UML، استعراض الواجهات الفعلية، بالإضافة إلى مخطط نموذج العمل التجاري (BMC) "
        "وأسس التسويق لتحويل المشروع إلى مؤسسة ناشئة مستدامة."
    )
    add_h2(doc, "Abstract (English)")
    add_body(
        doc,
        "Campus is a verified academic social network tailored for Algerian universities. It addresses the lack of verified "
        "academic spaces and the difficulty of studying lengthy PDF documents. It features dual verification (student ID card "
        "linked to PROGRES for students, and .dz institutional email for professors), social feeds, real-time chat, notifications, "
        "and an integrated AI assistant (Campus AI) for interactive PDF Q&A. Alongside UML analysis, design, and screen-by-screen "
        "walkthroughs, this thesis presents the Business Model Canvas (BMC) and marketing fundamentals to launch Campus as a startup."
    )
    add_h2(doc, "Résumé (Français)")
    add_body(
        doc,
        "Campus est un réseau social académique vérifié destiné aux universités algériennes. Il propose une double vérification "
        "(carte d'étudiant PROGRES et e-mail institutionnel .dz pour les enseignants), un fil d'actualités académique, la messagerie "
        "instantanée, ainsi qu'un assistant IA (Campus AI) permettant de dialoguer avec les fichiers PDF. Le mémoire couvre l'état "
        "de l'art, la conception UML, la présentation des écrans, le Business Model Canvas (BMC) et les fondements marketing."
    )

    # Page 5: Table of Contents
    next_p()
    add_h1(doc, "فهرس المحتويات")
    toc_rows = [
        ["الصفحات التمهيدية (الغلاف، الإهداء، الشكر، الملخصات، القوائم)", "1 – 7"],
        ["المقدمة العامة", "8 – 10"],
        ["قسم الأهداف (الأكاديمية، الوظيفية، والاقتصادية)", "11 – 13"],
        ["الفصل الأول: الإطار النظري والدراسة المرجعية", "14 – 25"],
        ["الفصل الثاني: التحليل والتصميم (UML والتفاعل بين الـ Actors)", "26 – 41"],
        ["الفصل الثالث: شرح التطبيق صفحة بصفحة (Screenshots وعناصرها)", "42 – 55"],
        ["الفصل الرابع: مخطط نموذج العمل التجاري (BMC) وأسس التسويق", "56 – 71"],
        ["خاتمة عامة وآفاق مستقبلية", "72 – 74"],
        ["المراجع والملاحق", "75 – 80"],
    ]
    add_styled_table(doc, ["القسم / الفصل", "الصفحات"], toc_rows)

    # Page 6: List of Figures & Tables
    next_p()
    add_h1(doc, "قائمة الأشكال والمخططات")
    add_styled_table(
        doc,
        ["رقم الشكل", "عنوان الشكل"],
        [
            ["الشكل 1", "منهجية العمل التطويرية والتجارية لمشروع Campus"],
            ["الشكل 2", "مخطط حالات الاستخدام العام (Use Case Diagram)"],
            ["الشكل 3", "مخطط التسلسل: تسجيل الدخول والتحقق من الهوية"],
            ["الشكل 4", "مخطط التسلسل: نشر منشور مرفق بملف PDF"],
            ["الشكل 5", "مخطط التسلسل: التفاعل مع ملف PDF عبر Campus AI"],
            ["الشكل 6", "مخطط التسلسل: المحادثة الفورية وحالة الاتصال"],
            ["الشكل 7", "مخطط النشاط (Activity Diagram) لمسار التوثيق"],
            ["الشكل 8", "مخطط الأصناف المفاهيمي العام (Conceptual Class Diagram)"],
            ["الشكل 9", "المعمارية العامة عالية المستوى للتطبيق"],
            ["الأشكال 10–21", "لقطات شاشة تطبيق Campus الفعلية وشرح عناصرها"],
            ["الشكل 22", "مخطط نموذج العمل التجاري الكامل (Business Model Canvas)"],
        ],
    )

    # Page 7: Abbreviations
    next_p()
    add_h1(doc, "قائمة الاختصارات والمصطلحات")
    add_styled_table(
        doc,
        ["الاختصار", "المصطلح الكامل", "المعنى بالعربية"],
        [
            ["AI / LLM", "Artificial Intelligence / Large Language Model", "الذكاء الاصطناعي / النماذج اللغوية الكبيرة"],
            ["API", "Application Programming Interface", "واجهة برمجة التطبيقات"],
            ["BaaS", "Backend as a Service", "خدمات الواجهة الخلفية السحابية"],
            ["BMC", "Business Model Canvas", "مخطط نموذج العمل التجاري"],
            ["CAC / LTV", "Customer Acquisition Cost / Lifetime Value", "تكلفة الاستحواذ / القيمة الدائمة للمستخدم"],
            ["EdTech", "Educational Technology", "تكنولوجيا التعليم"],
            ["IP", "Intellectual Property", "الملكية الفكرية"],
            ["KPI", "Key Performance Indicator", "مؤشر الأداء الرئيسي"],
            ["ML Kit", "Google Machine Learning Kit", "حزمة التعلم الآلي للهاتف المحمول"],
            ["MVP", "Minimum Viable Product", "المنتج الأولي القابل للاستخدام"],
            ["OCR", "Optical Character Recognition", "التعرف الضوئي على النصوص"],
            ["PDF", "Portable Document Format", "صيغة المستندات المحمولة"],
            ["QR", "Quick Response Code", "رمز الاستجابة السريعة"],
            ["UML", "Unified Modeling Language", "لغة النمذجة الموحدة"],
            ["UI / UX", "User Interface / User Experience", "واجهة وتجربة المستخدم"],
        ],
    )

    # =========================================================================
    # PAGES 8-10: المقدمة العامة (3 صفحات)
    # =========================================================================
    intro_pages = [
        (
            "مقدمة عامة – السياق والإطار الوطني",
            [
                "شهد قطاع التعليم العالي في الجزائر خلال السنوات الأخيرة تحولاً رقمياً متسارعاً، تُوّج باعتماد منصات رقمية وطنية مثل منصة بروغرس (PROGRES)، "
                "وبروز توجه استراتيجي لتعزيز الابتكار وريادة الأعمال الجامعية عبر القرار الوزاري رقم 1275 الذي يربط مشاريع التخرج بتأسيس المؤسسات الناشئة.",
                "وفي خضم هذا التحول، لا يزال الطالب الجامعي والأستاذ يواجهان فراغاً حقيقياً في وجود فضاء رقمي اجتماعي أكاديمي موثّق يجمع بين سهولة التواصل اليومي "
                "وبين الأدوات الذكية المساعدة على البحث والمراجعة العلمية، بعيداً عن ضوضاء شبكات التواصل العامة ومجموعاتها غير المنظمة.",
                "من هنا انطلقت فكرة مشروع Campus كمنصة جامعية متكاملة صُممت خصيصاً لبيئة التعليم العالي الجزائرية، تستثمر الهوية الرقمية للطالب والأستاذ "
                "وتدمج تقنيات الذكاء الاصطناعي التوليدي مباشرة في صميم تجربة القراءة والنقاش العلمي."
            ],
        ),
        (
            "الإشكالية والحل المقترح",
            [
                "تتمحور إشكالية المشروع حول السؤال الرئيسي التالي: كيف يمكن بناء منصة اجتماعية أكاديمية موثّقة وآمنة للجامعات الجزائرية، "
                "تتيح التواصل الفعّال بين الطلبة والأساتذة وتُحسّن من فهم المستندات العلمية (PDF) باستخدام الذكاء الاصطناعي، "
                "مع قابلية تحويلها إلى مؤسسة ناشئة ذات نموذج عمل مربح ومستدام؟",
                "وتتفرع عن هذه الإشكالية تساؤلات فرعية مهمة: كيف نضمن موثوقية الحسابات ومنع الحسابات الوهمية دون تعقيد تجربة التسجيل؟ "
                "كيف نحافظ على تركيز المحتوى داخل الفضاء الجامعي؟ وكيف نصمم نموذج إيرادات وتسويق يتناسب مع القدرة الشرائية للطالب الجزائري؟",
                "يقدّم Campus حلاً عملياً يجمع بين التحقق المزدوج من الهوية (بطاقة الطالب المرتبطة بـ PROGRES للطلبة، والبريد الجامعي .dz للأساتذة)، "
                "ومساعد Campus AI للدردشة التفاعلية مع ملفات PDF، ضمن واجهة حديثة وسريعة ومبسّطة."
            ],
        ),
        (
            "منهجية العمل وهيكلة المذكرة",
            [
                "اعتمدنا في إنجاز هذا المشروع منهجية مزدوجة تجمع بين التطوير البرمجي المرن (Agile) لبناء نموذج أولي (MVP) فعّال ومجرّب، "
                "ومنهجية Lean Startup للتحقق من المشكلة والسوق وصياغة نموذج العمل التجاري (BMC) واستراتيجية التسويق.",
                "وقد تم تقسيم هذه المذكرة إلى أربعة فصول رئيسية بالإضافة إلى قسم الأهداف:",
                "• قسم الأهداف: يوضح الأهداف الأكاديمية والوظيفية والاقتصادية للمشروع.",
                "• الفصل الأول (الإطار النظري والدراسة المرجعية): يعرض المفاهيم الأساسية ومقارنة مع الحلول المشابهة.",
                "• الفصل الثاني (التحليل والتصميم): يركز على مخططات UML وكيفية التفاعل بين الـ Actors داخل التطبيق.",
                "• الفصل الثالث (شرح التطبيق صفحة بصفحة): يوثّق الشاشات الفعلية للتطبيق وعناصرها مع حماية الملكية الفكرية.",
                "• الفصل الرابع (BMC وأسس التسويق): يفصّل نموذج العمل التجاري، شرائح العملاء، واستراتيجية التسويق والنمو."
            ],
        ),
    ]
    for idx, (title, paras) in enumerate(intro_pages):
        next_p()
        if idx == 0:
            add_chapter_banner(doc, "مقدمة عامة", "السياق الوطني والإشكالية ومنهجية العمل")
        add_h1(doc, title)
        for ptxt in paras:
            add_body(doc, ptxt)
        if idx == 0:
            add_callout(
                doc,
                "الفكرة المحورية لمشروع Campus",
                "منصة جامعية جزائرية موثّقة تجمع التواصل الأكاديمي الفعّال + تحليل ملفات PDF بالذكاء الاصطناعي في تجربة واحدة."
            )
        if idx == 2:
            add_placeholder_box(doc, "الشكل 1: منهجية العمل التطويرية والتجارية لمشروع Campus", height_lines=6)

    # =========================================================================
    # PAGES 11-13: قسم الأهداف (3 صفحات)
    # =========================================================================
    next_p()
    add_chapter_banner(doc, "قسم الأهداف", "أهداف المشروع على المدى القريب والمتوسط")
    add_h1(doc, "1. الأهداف الأكاديمية والاجتماعية")
    add_body(
        doc,
        "يسعى مشروع Campus إلى الارتقاء بجودة التواصل داخل الوسط الجامعي الجزائري من خلال توفير بيئة رقمية موثّقة ومخصّصة بالكامل "
        "للمعرفة العلمية والنقاش الأكاديمي الرصين."
    )
    add_bullet(doc, "بناء مجتمع جامعي موثّق:", "الحد من الحسابات الوهمية عبر ربط التسجيل بالهوية الطلابية والأكاديمية الحقيقية.")
    add_bullet(doc, "تقريب التواصل بين الطالب والأستاذ:", "إتاحة قناة مباشرة ومنظمة لتبادل المراجع والمناقشات العلمية خارج أوقات المحاضرات.")
    add_bullet(doc, "مكافحة تشتت المعلومات:", "جمع المنشورات والمراجع والأسئلة في مساحة متخصصة بدلاً من ضياعها في مجموعات الدردشة العامة.")
    add_bullet(doc, "دعم الثقافة الرقمية:", "تشجيع الطلبة والأساتذة على توظيف أدوات الذكاء الاصطناعي بشكل مسؤول ومفيد في البحث والمراجعة.")

    next_p()
    add_h1(doc, "2. الأهداف الوظيفية والمنتج الأولي (MVP)")
    add_body(
        doc,
        "على مستوى المنتج التطبيقي، يركز Campus على تقديم تجربة استخدام سلسة ومباشرة تركز على الميزات الأساسية ذات القيمة العالية:"
    )
    add_styled_table(
        doc,
        ["الهدف الوظيفي", "الوصف", "القيمة المضافة"],
        [
            ["التوثيق المزدوج", "تحقق آلي للطالب ببطاقته، ودخول الأستاذ ببريد .dz", "ثقة وأمان أعلى داخل المجتمع"],
            ["المنشورات الأكاديمية", "نشر نصوص، صور، وملفات PDF مع تفاعل فوري", "تنظيم المحتوى العلمي وتسهيل تداوله"],
            ["مساعد Campus AI", "دردشة ذكية مع ملف PDF المرفق بلغة المستخدم", "اختصار وقت القراءة والفهم"],
            ["التواصل الفوري", "محادثات خاصة، إشعارات، وحالة اتصال حية", "استجابة سريعة وتفاعل مستمر"],
            ["البحث والتخصيص", "بحث مفلتر حسب الفئات، وتخصيص ألوان التطبيق", "راحة بصرية وسهولة وصول للمعلومة"],
        ],
    )

    next_p()
    add_h1(doc, "3. الأهداف الاقتصادية وهدف المؤسسة الناشئة")
    add_body(
        doc,
        "في إطار القرار 1275، لا يقتصر هدف Campus على إنجاز تطبيق تقني فحسب، بل يمتد إلى تأسيس مؤسسة ناشئة (Startup) قابلة للنمو "
        "والاستدامة المالية في السوق الجزائري ثم التوسع إقليمياً."
    )
    add_styled_table(
        doc,
        ["المرحلة الزمنية", "الهدف التجاري", "مؤشر النجاح (KPI)"],
        [
            ["الأشهر 1–3 (الإطلاق التجريبي)", "اختبار النسخة الأولية في جامعة واحدة", "500 – 1,000 مستخدم موثّق"],
            ["الأشهر 4–6 (التوسع الأولي)", "استقطاب النوادي الطلابية والأساتذة", "5 جامعات نشطة ومعدل احتفاظ > 40%"],
            ["الأشهر 7–12 (النمو الوطني)", "تفعيل الباقات المدفوعة لمساعد الذكاء الاصطناعي", "10,000+ مستخدم وشراكات B2B أولى"],
            ["السنة 2–3 (الاستدامة)", "الحصول على وسم Label والتوسع الإقليمي", "تحقيق نقطة التعادل ونمو إيرادات مستقر"],
        ],
    )

    # =========================================================================
    # PAGES 14-25: الفصل الأول: الإطار النظري والدراسة المرجعية (12 صفحة)
    # =========================================================================
    ch1_pages = [
        ("1.1 الشبكات الاجتماعية الأكاديمية", "تُعرّف الشبكات الاجتماعية الأكاديمية بأنها منصات رقمية تهدف إلى ربط الباحثين والأساتذة والطلبة لتبادل المعرفة والمصادر العلمية. وقد أثبتت هذه المنصات قدرتها على تسريع الوصول إلى المعلومة وبناء رأس مال معرفي مشترك، إلا أن معظمها موجه للباحثين الدوليين وليس لاحتياجات الطالب الجامعي اليومية في البيئة المحلية."),
        ("1.2 تحديات التحقق من الهوية الرقمية في الجامعات", "يُعدّ التحقق من الهوية حجر الزاوية في أي مجتمع أكاديمي؛ إذ إن غيابه يؤدي إلى تدني جودة النقاش وانتشار المحتوى العشوائي أو الانتحال. لذا تعتمد الأنظمة الحديثة على أساليب تحقق متعددة العوامل (مثل البريد المؤسسي المعتمد ورموز QR الرسمية) لتحقيق توازن بين الأمان وسهولة التسجيل."),
        ("1.3 لمحة عامة عن تطوير التطبيقات متعددة المنصات", "لضمان وصول المنصة إلى أكبر شريحة ممكنة من الطلبة بمختلف أجهزتهم (Android و iOS) وبأقل تكلفة تشغيلية مناسبة لمؤسسة ناشئة، اعتمد المشروع على نهج التطوير متعدد المنصات (Cross-Platform)، الذي يوفّر قاعدة شيفرة موحدة، وأداءً عالياً، وسرعة في إطلاق التحديثات."),
        ("1.4 الخدمات السحابية الفورية (BaaS)", "تعتمد التطبيقات الاجتماعية الحديثة على منصات الخدمات السحابية (Backend-as-a-Service) لتسريع بناء البنية التحتية، إدارة المصادقة، وتحديث المنشورات والرسائل والإشعارات لحظياً (Real-time)، مما يسمح للفريق المؤسس بالتركيز على تجربة المستخدم والقيمة التجارية بدلاً من إدارة الخوادم التقليدية."),
        ("1.5 الرؤية الحاسوبية على الأجهزة المحمولة", "تسمح تقنيات التعلم الآلي المدمجة في الهواتف (On-Device ML) بإجراء فحوصات سريعة دون إرسال صور بطاقات الطلبة إلى خوادم خارجية بشكل مفرط، مما يعزز الخصوصية والسرعة. وتشمل هذه الفحوصات قراءة رموز QR، التعرف الضوئي على النصوص (OCR)، وكشف وجود الوجه على الوثيقة."),
        ("1.6 الذكاء الاصطناعي التوليدي وفهم المستندات", "أحدثت النماذج اللغوية الكبيرة (LLMs) نقلة نوعية في أساليب التعلم؛ إذ أصبح بإمكان الطالب طرح أسئلة مباشرة على ملفات المحاضرات والمقالات العلمية بصيغة PDF والحصول على ملخصات وشروحات فورية ومهيكلة بنفس لغة سؤاله، وهو ما يحوّل القراءة السلبية إلى تعلم تفاعلي نشط."),
        ("1.7 خصوصية وأمان البيانات في منصات EdTech", "يتطلب التعامل مع بيانات الطلبة والأساتذة التزاماً صارماً بمبادئ حماية الخصوصية وتقليل البيانات المخزنة (Data Minimization). ويحرص مشروع Campus على عدم نشر البيانات الحساسة، وفصل صلاحيات الوصول بين المستخدمين، وتجنّب كشف أي تفاصيل تقنية داخلية في المخرجات العامة."),
        ("1.8 دراسة مقارنة للحلول المشابهة (1/2)", "عند تحليل الواقع الحالي، نجد أن الطلبة الجزائريين يعتمدون على مجموعة متفرقة من الأدوات: مجموعات Facebook و Telegram للتواصل، ResearchGate أو LinkedIn للتعريف المهني، وتطبيقات خارجية منفصلة لتلخيص ملفات PDF. هذا التشتت يفرض تكلفة زمنية وجهداً ذهنياً إضافياً على الطالب."),
        ("1.9 دراسة مقارنة للحلول المشابهة (2/2)", "تفتقر المجموعات العامة إلى أي آلية تحقق جامعية، مما يسمح بدخول غير المعنيين وضياع الملفات المهمة وسط مئات الرسائل غير الأكاديمية. في المقابل، تبدو المنصات العالمية مثل ResearchGate معقدة للطلبة في سنواتهم الأولى ولا تدعم السياق الجزائري (PROGRES و .dz)."),
        ("1.10 جدول المقارنة الشامل", "يوضح الجدول التالي الفارق الجوهري بين مشروع Campus والمنصات المتداولة حالياً لدى الطلبة:"),
        ("1.11 القيمة المضافة والفجوة السوقية", "تكشف المقارنة عن فجوة واضحة في السوق الجامعي الجزائري: غياب منصة واحدة موثّقة محلياً تجمع بين التواصل الاجتماعي الأكاديمي وبين مساعد ذكاء اصطناعي مدمج داخل المنشورات لقراءة الـ PDF مباشرة دون مغادرة التطبيق أو دفع اشتراكات أجنبية باهظة."),
        ("1.12 خلاصة الفصل الأول", "تؤكد الدراسة النظرية والمرجعية أن الظروف التقنية والاجتماعية في الجزائر مهيأة تماماً لنجاح منصة أكاديمية موثّقة مثل Campus. ويضع هذا الفصل الأساس المفاهيمي الذي سيبنى عليه التحليل والتصميم في الفصل الثاني."),
    ]
    for idx, (h, txt) in enumerate(ch1_pages):
        next_p()
        if idx == 0:
            add_chapter_banner(doc, "الفصل الأول", "الإطار النظري والدراسة المرجعية (État de l'art)")
        add_h1(doc, h)
        add_body(doc, txt)
        if idx == 9:
            add_styled_table(
                doc,
                ["المعيار", "Campus", "Facebook / Telegram", "ResearchGate", "أدوات PDF AI منفصلة"],
                [
                    ["توثيق جامعي جزائري (PROGRES/.dz)", "نعم (مدمج)", "لا", "جزئي (عالمي)", "لا"],
                    ["تواصل اجتماعي أكاديمي", "نعم", "مختلط/عشوائي", "رسمي للباحثين", "لا"],
                    ["دردشة ذكية مدمجة مع PDF المنشور", "نعم (Campus AI)", "لا", "لا", "نعم (بشكل منفصل)"],
                    ["دردشة فورية وإشعارات", "نعم", "نعم", "محدودة", "لا"],
                    ["ملاءمة للطالب الجزائري", "عالية جداً", "متوسطة", "منخفضة", "متوسطة"],
                ],
            )
        else:
            add_body(
                doc,
                "وتكمن أهمية هذه النقطة في توجيه القرارات التصميمية والتجارية لمشروع Campus، بحيث يظل التركيز منصباً على بساطة التجربة، "
                "سرعة الاستجابة، وموثوقية المحتوى الأكاديمي داخل الحرم الجامعي."
            )
            add_callout(
                doc,
                "خلاصة تطبيقية لمشروع Campus",
                "توظيف التقنيات الحديثة كأدوات لخدمة الطالب والأستاذ بشكل خفي وسلس، دون إثقال المستخدم بتعقيدات تقنية أو حسابات غير موثّقة."
            )

    # =========================================================================
    # PAGES 26-41: الفصل الثاني: التحليل والتصميم – UML والـ Actors (16 صفحة)
    # =========================================================================
    ch2_pages = [
        ("2.1 مدخل إلى التحليل والتصميم بلغة UML", "تُعدّ لغة النمذجة الموحدة (UML) الأداة القياسية لتمثيل سلوك النظام وتفاعل مكوناته بشكل واضح ومفهوم للمناقشين والمطورين، مع الحفاظ الكامل على سرية الشيفرة المصدرية الداخلية."),
        ("2.2 المتطلبات الوظيفية الأساسية", "تتضمن المتطلبات الوظيفية: تسجيل الدخول حسب الدور، التحقق من الهوية، استعراض المنشورات، إنشاء منشور (نص/صورة/PDF)، التفاعل (إعجاب/تعليق)، الدردشة مع PDF عبر Campus AI، المحادثات الخاصة، الإشعارات، البحث المفلتر، وتخصيص المظهر."),
        ("2.3 المتطلبات غير الوظيفية", "تشمل الأداء العالي وسرعة التحديث اللحظي، أمان الحسابات وحماية خصوصية البطاقات الطلابية، سهولة الاستخدام (UX) بلغة تصميم متناسقة، وقابلية التوسع لاستيعاب عدة جامعات."),
        ("2.4 تحديد الفاعلين (Actors) داخل النظام", "يرتكز تفاعل Campus على خمسة فاعلين رئيسيين يتكاملون لتقديم الخدمة المتكاملة:"),
        ("2.5 مخطط حالات الاستخدام العام (Use Case Diagram)", "يوضح هذا المخطط حدود النظام وجميع حالات الاستخدام المتاحة للطالب والأستاذ وتفاعلهما مع الأنظمة المساندة."),
        ("2.6 توصيف حالات الاستخدام: المصادقة والتوثيق", "يفصّل هذا الجدول خطوات الدخول للنظام والتمييز بين مسار الطالب ومسار الأستاذ (الشرط الأساسي، السيناريو الرئيسي، والحالات الاستثنائية)."),
        ("2.7 توصيف حالات الاستخدام: المنشورات و Campus AI", "يفصّل هذا الجدول آلية نشر منشور مرفق بملف PDF وكيف يقوم الطالب بفتح نافذة Campus AI لطرح الأسئلة وتلقي الإجابات المهيكلة."),
        ("2.8 مخطط التسلسل (1): تسجيل الدخول والتحقق", "يبيّن تتابع الرسائل بين المستخدم، واجهة التطبيق، خدمة المصادقة، ونظام التحقق من بطاقة الطالب (QR/OCR/Face) أو بريد .dz."),
        ("2.9 مخطط التسلسل (2): نشر منشور مرفق بملف PDF", "يوضح التفاعل عند كتابة منشور، اختيار ملف PDF، حفظه وإتاحته فوراً في الصفحة الرئيسية لبقية الطلبة والأساتذة."),
        ("2.10 مخطط التسلسل (3): الدردشة مع PDF عبر Campus AI", "يوضح كيف يرسل الطالب سؤاله من شاشة الدردشة الذكية، ثم يعالج Campus AI محتوى المستند المرفق ويعيد إجابة منظمة بنفس اللغة."),
        ("2.11 مخطط التسلسل (4): المحادثة الفورية وحالة الاتصال", "يوضح آلية إرسال رسالة خاصة بين مستخدمين، تحديث الإشعارات، وتحديث حالة التواجد المباشر (Online / Last Seen)."),
        ("2.12 مخطط النشاط (Activity Diagram): مسار التوثيق", "يمثل التدفق المنطقي والقرارات المتخذة أثناء فحص بطاقة الطالب (مسح QR صحيح + نص + كشف وجه) قبل منح صلاحية الدخول."),
        ("2.13 مخطط الأصناف المفاهيمي العام (Class Diagram)", "يعرض الكيانات المفاهيمية الرئيسية للنظام وعلاقاتها العامة (المستخدم، المنشور، التعليق، المحادثة، الرسالة، الإشعار) دون كشف تفاصيل داخلية حساسة."),
        ("2.14 المعمارية العامة عالية المستوى (High-Level)", "يعتمد التطبيق معمارية منظّمة تفصل بين طبقة العرض (الواجهات)، طبقة البيانات والخدمات، والخدمات الخارجية (المصادقة، السحابة، الذكاء الاصطناعي) لضمان سهولة الصيانة وحماية الملكية الفكرية."),
        ("2.15 مصفوفة التفاعل بين الـ Actors والنظام", "يلخص الجدول التالي صلاحيات وتفاعلات كل فاعل مع وظائف Campus الرئيسية:"),
        ("2.16 خلاصة الفصل الثاني", "قدّم هذا الفصل تصوراً واضحاً ودقيقاً لسلوك التطبيق وتفاعل الفاعلين داخله عبر مخططات UML المعتمدة، مما يمهّد لاستعراض الواجهات الفعلية صفحة بصفحة في الفصل الثالث."),
    ]
    for idx, (h, txt) in enumerate(ch2_pages):
        next_p()
        if idx == 0:
            add_chapter_banner(doc, "الفصل الثاني", "التحليل والتصميم (UML والتفاعل بين الـ Actors)")
        add_h1(doc, h)
        add_body(doc, txt)
        if idx == 3:
            add_styled_table(
                doc,
                ["الفاعل (Actor)", "النوع", "الدور داخل تطبيق Campus"],
                [
                    ["الطالب (Student)", "فاعل بشري", "التحقق ببطاقة الطالب، النشر، التفاعل، الدردشة مع PDF، والتواصل"],
                    ["الأستاذ (Professor)", "فاعل بشري", "الدخول ببريد جامعي .dz، نشر المحتوى الأكاديمي، والتفاعل مع الطلبة"],
                    ["نظام التحقق (ML Kit)", "نظام مساند", "فحص رمز QR والنص وكشف الوجه على بطاقة الطالب محلياً"],
                    ["Campus AI (Gemini)", "نظام ذكي خارجي", "تحليل ملف PDF المرفق والإجابة على أسئلة المستخدم بدقة"],
                    ["الخدمات السحابية (Firebase)", "بنية خلفية", "إدارة الحسابات، تخزين البيانات، والبث اللحظي للرسائل والإشعارات"],
                ],
            )
        elif idx == 4:
            add_placeholder_box(doc, "الشكل 2: مخطط حالات الاستخدام العام (Use Case Diagram) لتطبيق Campus", height_lines=10)
        elif idx == 5:
            add_styled_table(
                doc,
                ["العنصر", "التفصيل"],
                [
                    ["اسم الحالة", "تسجيل الدخول والتحقق من الهوية"],
                    ["الفاعل", "الطالب / الأستاذ"],
                    ["الشرط المسبق", "توفر اتصال إنترنت وبطاقة طالب سارية (للطالب) أو بريد .dz (للأستاذ)"],
                    ["السيناريو الرئيسي", "اختيار الدور ← المصادقة ← التحقق من الأهلية ← التوجيه إلى الصفحة الرئيسية"],
                    ["السيناريو البديل", "في حال رفض البريد أو فشل فحص البطاقة، تُعرض رسالة توجيهية لإعادة المحاولة"],
                ],
            )
        elif idx == 6:
            add_styled_table(
                doc,
                ["العنصر", "التفصيل"],
                [
                    ["اسم الحالة", "التفاعل مع ملف PDF عبر Campus AI"],
                    ["الفاعل", "الطالب / الأستاذ  +  Campus AI"],
                    ["الشرط المسبق", "وجود منشور يحتوي على ملف PDF مرفق"],
                    ["السيناريو الرئيسي", "فتح المنشور ← الدخول إلى شاشة Campus AI ← طرح سؤال ← عرض الإجابة المهيكلة"],
                    ["النتيجة", "فهم أسرع للمستند مع الحفاظ على سياق المحادثة"],
                ],
            )
        elif idx == 7:
            add_placeholder_box(doc, "الشكل 3: مخطط التسلسل (Sequence Diagram) – تسجيل الدخول والتحقق من الهوية", height_lines=9)
        elif idx == 8:
            add_placeholder_box(doc, "الشكل 4: مخطط التسلسل (Sequence Diagram) – نشر منشور مرفق بملف PDF", height_lines=9)
        elif idx == 9:
            add_placeholder_box(doc, "الشكل 5: مخطط التسلسل (Sequence Diagram) – الدردشة مع PDF عبر Campus AI", height_lines=9)
        elif idx == 10:
            add_placeholder_box(doc, "الشكل 6: مخطط التسلسل (Sequence Diagram) – المحادثة الفورية وحالة الاتصال", height_lines=9)
        elif idx == 11:
            add_placeholder_box(doc, "الشكل 7: مخطط النشاط (Activity Diagram) – مسار التحقق الثلاثي بـ ML Kit", height_lines=9)
        elif idx == 12:
            add_placeholder_box(doc, "الشكل 8: مخطط الأصناف المفاهيمي العام (Conceptual Class Diagram)", height_lines=9)
        elif idx == 13:
            add_placeholder_box(doc, "الشكل 9: المعمارية العامة عالية المستوى (High-Level Architecture)", height_lines=9)
        elif idx == 14:
            add_styled_table(
                doc,
                ["الوظيفة", "طالب", "أستاذ (.dz)", "ML Kit", "Campus AI"],
                [
                    ["المصادقة واختيار الدور", "✓", "✓", "–", "–"],
                    ["التحقق ببطاقة الطالب", "✓", "معفى", "✓", "–"],
                    ["إنشاء منشور / إرفاق PDF", "✓", "✓", "–", "–"],
                    ["الدردشة مع PDF", "✓", "✓", "–", "✓"],
                    ["الدردشة الفورية والإشعارات", "✓", "✓", "–", "–"],
                ],
            )

    # =========================================================================
    # PAGES 42-55: الفصل الثالث: شرح التطبيق صفحة بصفحة (14 صفحة)
    # =========================================================================
    screens = [
        ("3.1 شاشة تسجيل الدخول واختيار الدور", "الشكل 10: شاشة تسجيل الدخول (Login Screen)",
         "تمثل البوابة الأولى للتطبيق، وتسمح للمستخدم باختيار صفته بوضوح قبل الدخول.",
         [["1", "شعار Campus", "يعكس الهوية البصرية للمنصة"],
          ["2", "اختيار الدور (طالب / أستاذ)", "تحديد مسار التحقق المناسب تلقائياً"],
          ["3", "زر المتابعة عبر Google / بريد .dz", "بدء عملية المصادقة الآمنة"]]),
        ("3.2 شاشة التحقق من بطاقة الطالب بالكاميرا", "الشكل 11: شاشة التحقق من بطاقة الطالب",
         "تعمل آلياً للتحقق من صفة الطالب قبل فتح التطبيق، مما يضمن بيئة جامعية موثّقة.",
         [["1", "إطار الكاميرا الموجه", "يحدد مكان وضع البطاقة أفقياً"],
          ["2", "مؤشرات التحقق الثلاثية", "تعرض حالة فحص QR والنص والوجه"],
          ["3", "زر الفلاش (Torch)", "يحسّن القراءة في الإضاءة المنخفضة"]]),
        ("3.3 الصفحة الرئيسية (Home Feed)", "الشكل 12: الصفحة الرئيسية (Home Feed Screen)",
         "تجمع أحدث المنشورات الأكاديمية من الطلبة والأساتذة مع إمكانية التفاعل الفوري والوصول السريع للأقسام.",
         [["1", "شريط علوي (AppBar)", "يضم اسم التطبيق، الإشعارات، والرسائل"],
          ["2", "مؤلف المنشور السريع", "يتيح الانتقال المباشر لإنشاء منشور"],
          ["3", "بطاقة المنشور", "تعرض الكاتب، التخصص، النص، الصورة أو PDF"],
          ["4", "شريط التفاعل", "أزرار الإعجاب، التعليق، وفتح Campus AI"]]),
        ("3.4 شاشة إنشاء منشور جديد", "الشكل 13: شاشة إنشاء منشور (Create Post Screen)",
         "تمكّن الطالب أو الأستاذ من مشاركة محتوى أكاديمي، صور توضيحية، أو ملفات PDF تعليمية.",
         [["1", "حقل كتابة النص", "إدخال محتوى المنشور أو السؤال"],
          ["2", "أزرار الإرفاق (صورة / PDF)", "إضافة وسائط أو مراجع علمية"],
          ["3", "زر النشر", "حفظ المنشور ومشاركته لحظياً في الـ Feed"]]),
        ("3.5 شاشة تفاصيل المنشور والتعليقات", "الشكل 14: شاشة تفاصيل المنشور (Post Details)",
         "تعرض المنشور بالكامل مع سلسلة النقاش والتعليقات المتبادلة بين الطلبة والأساتذة.",
         [["1", "محتوى المنشور الكامل", "النص، الصورة، أو مرفق PDF"],
          ["2", "قائمة التعليقات", "عرض الردود مع زر إعجاب لكل تعليق"],
          ["3", "حقل إضافة تعليق", "المشاركة الفورية في النقاش الأكاديمي"]]),
        ("3.6 شاشة الدردشة مع PDF بالذكاء الاصطناعي (Campus AI)", "الشكل 15: شاشة Campus AI للدردشة مع PDF",
         "تُعدّ الميزة التنافسية الأبرز في Campus، حيث تتيح للمستخدم طرح أسئلة مباشرة على ملف PDF المرفق بالمنشور.",
         [["1", "اسم الملف المرفق", "يوضح المستند الذي يتم تحليله"],
          ["2", "اقتراحات الأسئلة الجاهزة", "مثل: تلخيص الملف أو استخراج النقاط الأساسية"],
          ["3", "منطقة المحادثة", "عرض الأسئلة وإجابات الذكاء الاصطناعي بصيغة واضحة"],
          ["4", "حقل الإرسال", "كتابة أي سؤال بالعربية أو الإنجليزية أو الفرنسية"]]),
        ("3.7 شاشة الملف الشخصي (Profile Screen)", "الشكل 16: شاشة الملف الشخصي",
         "تبرز هوية المستخدم الأكاديمية، التخصص، مستوى التوثيق، عدد المتابعين، والمنشورات التي شاركها.",
         [["1", "صورة الحساب وشارة التوثيق", "توضح حالة التوثيق ودور المستخدم"],
          ["2", "إحصائيات الحساب", "عدد المنشورات، المتابعين، والمتابَعين"],
          ["3", "شريط الإجراءات", "تعديل الملف الشخصي أو المتابعة/المراسلة"],
          ["4", "قائمة المنشورات", "تعرض جميع منشورات المستخدم فقط بوضوح"]]),
        ("3.8 شاشة تعديل الملف الشخصي", "الشكل 17: شاشة تعديل الملف الشخصي (Edit Profile)",
         "تسمح للمستخدم بتحديث بياناته التعريفية وتخصصه ونبذته المختصرة وصورته الشخصية.",
         [["1", "تغيير الصورة", "اختيار صورة جديدة من الجهاز"],
          ["2", "حقول البيانات", "الاسم، اسم المستخدم، التخصص، والنبذة"],
          ["3", "زر حفظ التغييرات", "تحديث البيانات فوراً في السحابة"]]),
        ("3.9 شاشة البحث والفلترة", "الشكل 18: شاشة البحث (Search Screen)",
         "تسهّل الوصول السريع إلى الطلبة، الأساتذة، أو المنشورات حسب الفئة والتخصص.",
         [["1", "شريط البحث العلوي", "إدخال كلمات مفتاحية أو أسماء مستخدمين"],
          ["2", "شريط الفلترة", "تصفية النتائج حسب النوع/الفئة"],
          ["3", "قائمة النتائج", "عرض فوري للنتائج المطابقة مع إمكانية فتحها"]]),
        ("3.10 قائمة الرسائل الجانبية (Messages Drawer)", "الشكل 19: قائمة الرسائل الجانبية",
         "تجمع جميع المحادثات الخاصة النشطة للمستخدم في مكان واحد سهل الوصول من الصفحة الرئيسية.",
         [["1", "قائمة المحادثات", "الاسم، آخر رسالة، والتوقيت"],
          ["2", "مؤشر الاتصال الحي", "يوضح إن كان الطرف الآخر متصلاً حالياً"],
          ["3", "الفتح السريع", "النقر لفتح شاشة الدردشة الفورية"]]),
        ("3.11 شاشة الدردشة الفورية (Chat Screen)", "الشكل 20: شاشة الدردشة الفورية",
         "توفر محادثة مباشرة فورية بين الطلبة والأساتذة لمناقشة المواضيع الدراسية بخصوصية.",
         [["1", "معلومات الطرف الآخر", "الاسم وحالة التواجد (Online / Last Seen)"],
          ["2", "فقاعات الرسائل", "تمييز بصري واضح بين المرسل والمستقبل"],
          ["3", "حقل الإدخال وزر الإرسال", "كتابة الرسائل وإرسالها لحظياً"]]),
        ("3.12 قائمة الإشعارات الجانبية", "الشكل 21: قائمة الإشعارات (Notifications Drawer)",
         "تُبقي المستخدم على اطلاع دائم بكل التفاعلات (إعجابات، تعليقات، متابعات، رسائل).",
         [["1", "بطاقة الإشعار", "أيقونة نوع التفاعل، اسم الفاعل، وملخص الحدث"],
          ["2", "التمييز الزمني", "عرض وقت الإشعار بوضوح"],
          ["3", "التنقل المباشر", "الانتقال للمنشور أو الملف المعني عند النقر"]]),
        ("3.13 شاشة الإعدادات وتخصيص الثيم والألوان", "الشكل 22: شاشة الإعدادات وتخصيص المظهر",
         "تمنح المستخدم تحكماً في خصوصية حالة الاتصال وتخصيص ألوان واجهة التطبيق بما يناسب ذوقه.",
         [["1", "إعداد حالة الاتصال", "إظهار أو إخفاء حالة Online للآخرين"],
          ["2", "تخصيص الثيم", "اختيار الألوان الرئيسية والسطح وحفظها محلياً"],
          ["3", "تسجيل الخروج", "إنهاء الجلسة بأمان والعودة لشاشة الدخول"]]),
        ("3.14 خلاصة الفصل الثالث وتجربة المستخدم", None,
         "يُظهر الاستعراض صفحة بصفحة أن تطبيق Campus يتمتع ببنية واجهات نظيفة ومتسقة، تركز على الوظائف الأساسية التي تخدم الطالب والأستاذ فعلياً دون أي شاشات زائدة أو معقدة.",
         []),
    ]
    for idx, (h, cap, desc, tbl_rows) in enumerate(screens):
        next_p()
        if idx == 0:
            add_chapter_banner(doc, "الفصل الثالث", "شرح التطبيق صفحة بصفحة (Screenshots وشرح العناصر)")
        add_h1(doc, h)
        add_body(doc, desc)
        if cap:
            add_placeholder_box(doc, cap, height_lines=8)
        if tbl_rows:
            add_h2(doc, "شرح عناصر الصفحة:")
            add_styled_table(doc, ["الرقم", "العنصر / الزر", "الوظيفة داخل الصفحة"], tbl_rows)
        else:
            add_callout(
                doc,
                "ملاحظة حول حماية الملكية الفكرية",
                "تقتصر هذه المذكرة على عرض الواجهات الوظيفية وتجربة المستخدم الفعلية لإثبات جاهزية النموذج الأولي (MVP) دون نشر الشيفرة المصدرية أو مفاتيح الربط."
            )

    # =========================================================================
    # PAGES 56-71: الفصل الرابع: مخطط BMC وأسس التسويق (16 صفحة)
    # =========================================================================
    # 8 pages BMC
    bmc_pages = [
        ("4.1 مخطط نموذج العمل التجاري (Business Model Canvas)", "يمثل مخطط BMC الخريطة الاستراتيجية الشاملة التي توضح كيف يخلق مشروع Campus القيمة ويقدّمها للعملاء ويحقق الإيرادات لاستدامة المؤسسة الناشئة.", True),
        ("4.2 شرائح العملاء (Customer Segments)", "يستهدف Campus شرائح واضحة ومتكاملة: (1) طلبة الجامعات الجزائرية بمختلف تخصصاتهم، (2) الأساتذة والباحثون، (3) النوادي الطلابية والجمعيات العلمية، و(4) الجامعات والمؤسسات التعليمية كشركاء B2B في المراحل اللاحقة.", False),
        ("4.3 القيمة المقترحة (Value Proposition)", "تتمثل القيمة الفريدة في جمع ثلاثة عناصر في تطبيق واحد: بيئة جامعية موثّقة خالية من الفوضى، مساعد ذكاء اصطناعي فوري لقراءة وفهم ملفات PDF باللغة التي يختارها الطالب، وتواصل مباشر مع الأساتذة والزملاء.", False),
        ("4.4 القنوات (Channels) وعلاقات العملاء", "تعتمد القنوات على متاجر التطبيقات (Google Play / App Store)، سفراء الحرم الجامعي (Campus Ambassadors)، النوادي الطلابية، وحملات التواصل الاجتماعي. أما علاقات العملاء فتُبنى عبر الدعم السريع، التفاعل المستمر داخل المجتمع، وتخصيص تجربة التطبيق.", False),
        ("4.5 مصادر الإيرادات (Revenue Streams)", "يعتمد Campus نموذج Freemium مناسباً للطالب الجزائري: استخدام مجاني للوظائف الأساسية (التوثيق، النشر، الدردشة)، مع باقة اشتراك اختيارية مخفضة لاستخدام مكثّف لـ Campus AI، بالإضافة إلى باقات مؤسساتية للجامعات (B2B) ورعايات تعليمية غير مزعجة.", False),
        ("4.6 الموارد والأنشطة الرئيسية", "تشمل الموارد الرئيسية: المنصة والتطبيق (MVP)، الهوية البصرية والعلامة التجارية، قاعدة البيانات السحابية، وفريق التطوير والتسويق. وتشمل الأنشطة الرئيسية: تطوير وتحسين التطبيق، إدارة جودة المجتمع والتوثيق، عقد الشراكات الجامعية، وتشغيل الحملات التسويقية.", False),
        ("4.7 الشراكات الرئيسية (Key Partnerships)", "يبني المشروع شبكته على شراكات استراتيجية مع: حاضنات الأعمال الجامعية، النوادي الطلابية النشطة، الأساتذة المؤثرين في تخصصاتهم، ومزودي البنية السحابية وخدمات الذكاء الاصطناعي، إضافة إلى الجهات الداعمة للمؤسسات الناشئة.", False),
        ("4.8 هيكل التكاليف (Cost Structure)", "ينقسم هيكل التكاليف إلى تكاليف ثابتة (استضافة سحابية أساسية، تطوير وصيانة، تسويق أولي، إجراءات قانونية وتأسيس)، وتكاليف متغيرة ترتبط بحجم الاستخدام الفعلي لمساعد الذكاء الاصطناعي (Campus AI).", False),
    ]
    for idx, (h, txt, show_bmc) in enumerate(bmc_pages):
        next_p()
        if idx == 0:
            add_chapter_banner(doc, "الفصل الرابع", "مخطط نموذج العمل التجاري (BMC) وأسس التسويق")
        add_h1(doc, h)
        add_body(doc, txt)
        if show_bmc:
            add_styled_table(
                doc,
                ["الشراكات الرئيسية", "الأنشطة الرئيسية", "القيمة المقترحة", "علاقات العملاء", "شرائح العملاء"],
                [[
                    "الجامعات، النوادي الطلابية، حاضنات الأعمال، مزودو السحابة و AI",
                    "تطوير التطبيق، التوثيق، إدارة المجتمع، التسويق والشراكات",
                    "مجتمع جامعي موثّق + دردشة ذكية مع PDF + تواصل مباشر",
                    "مجتمع تفاعلي، دعم سريع، سفراء جامعيون",
                    "طلبة الجامعات، الأساتذة (.dz)، النوادي، والمؤسسات التعليمية",
                ]],
            )
            add_styled_table(
                doc,
                ["هيكل التكاليف", "الموارد الرئيسية", "القنوات", "مصادر الإيرادات"],
                [[
                    "السحابة، استهلاك AI، التطوير، التسويق، والتأسيس القانوني",
                    "تطبيق Campus، العلامة التجارية، فريق العمل، بنية سحابية",
                    "متاجر التطبيقات، سفراء الحرم، النوادي، السوشيال ميديا",
                    "Freemium لـ Campus AI، باقات B2B، رعايات تعليمية",
                ]],
            )
        else:
            add_callout(
                doc,
                "أثر هذا الركن على استدامة المؤسسة الناشئة",
                "يضمن وضوح هذا الركن قدرة Campus على التوسّع التدريجي في السوق الجزائري مع الحفاظ على تكلفة تشغيلية مرنة وملائمة لمرحلة الانطلاق."
            )

    # 8 pages Marketing Fundamentals
    mkt_pages = [
        ("4.9 مدخل إلى أسس التسويق الرقمي للـ EdTech", "لا يكفي جودة المنتج لضمان نجاح المؤسسة الناشئة؛ بل يجب أن يرافقها فهم دقيق لسلوك الطالب الجزائري وأسس التسويق التي تحوّل الزائر الأولي إلى مستخدم دائم ثم سفيراً للمنصة داخل جامعته."),
        ("4.10 تحليل الشخصيات المستهدفة (User Personas)", "تم تصميم شخصيتين محوريتين لتوجيه الرسائل التسويقية: شخصية (أمين) طالب ماستر يبحث عن تلخيص سريع لملفات PDF ومصادر موثوقة، وشخصية (د. سارة) أستاذة جامعية تريد قناة منظمة لمشاركة المراجع والتواصل مع طلبتها."),
        ("4.11 المزيج التسويقي (Product & Price)", "يركز المنتج (Product) على البساطة والموثوقية والذكاء الاصطناعي المدمج. أما التسعير (Price) فيتبع استراتيجية (Freemium) تضمن الدخول المجاني للجميع مع خيارات مدفوعة ميسورة ومناسبة للميزانية الطلابية."),
        ("4.12 المزيج التسويقي (Place & Promotion)", "توزيع التطبيق (Place) يتم رقمياً عبر متاجر Android و iOS. أما الترويج (Promotion) فيعتمد على التسويق بالمحتوى التعليمي القصير، الشراكة مع النوادي الطلابية، وحملات العودة الجامعية (Back-to-University)."),
        ("4.13 التموضع والهوية البصرية (Positioning)", "يتموضع Campus كـ «الفضاء الجامعي الرقمي الذكي» الذي يجمع بين الأناقة والبساطة والموثوقية. وتعكس الهوية البصرية (الأزرق الكحلي الأكاديمي مع لمسة حيوية) التوازن بين الجدية العلمية وروح الشباب."),
        ("4.14 استراتيجية الإطلاق والنمو (Go-to-Market)", "ينطلق التطبيق وفق ثلاث مراحل مدروسة: (1) إطلاق مغلق في جامعة واحدة لاختبار الأداء وجمع الملاحظات، (2) برنامج سفراء الجامعات (Campus Ambassadors) لنشر المنصة عضوياً، ثم (3) التوسع إلى جامعات أخرى عبر الشراكات."),
        ("4.15 مؤشرات قياس الأداء التسويقي (KPIs)", "لمراقبة فعالية التسويق وتوجيه الميزانية بذكاء، يتابع الفريق مؤشرات: معدل التحويل من التسجيل إلى التوثيق، معدل الاحتفاظ الأسبوعي/الشهري، تكلفة الاستحواذ على المستخدم (CAC)، ومعدل استخدام ميزة Campus AI."),
        ("4.16 خلاصة الفصل الرابع", "يُظهر هذا الفصل أن مشروع Campus يمتلك نموذج عمل تجاري واضحاً وقابلاً للتطبيق، مدعوماً باستراتيجية تسويق واقعية تلائم خصائص السوق الجامعي الجزائري وتؤسس لانطلاقة مستدامة كمؤسسة ناشئة."),
    ]
    for idx, (h, txt) in enumerate(mkt_pages):
        next_p()
        add_h1(doc, h)
        add_body(doc, txt)
        if idx == 1:
            add_styled_table(
                doc,
                ["السمة", "شخصية الطالب (أمين)", "شخصية الأستاذة (د. سارة)"],
                [
                    ["الهدف", "مراجعة أسرع وملخصات دقيقة لمراجع PDF", "مشاركة المراجع مع الطلبة في بيئة رسمية"],
                    ["العقبة الحالية", "فوضى المجموعات العامة وضيق الوقت", "كثرة الرسائل العشوائية وصعوبة التحقق"],
                    ["القيمة في Campus", "Campus AI + منشورات مرتبة وموثّقة", "دخول ببريد .dz وتواصل منظم ومباشر"],
                ],
            )
        elif idx == 5:
            add_styled_table(
                doc,
                ["المرحلة", "النطاق", "الآلية التسويقية الأساسية"],
                [
                    ["المرحلة 1", "جامعة تجريبية واحدة", "اختبار ميداني مع النوادي الطلابية وجمع التغذية الراجعة"],
                    ["المرحلة 2", "5 جامعات كبرى", "تفعيل سفراء الحرم الجامعي وصناعة محتوى تعليمي قصير"],
                    ["المرحلة 3", "التوسع الوطني", "شراكات مؤسساتية وحملات رقمية موجّهة مع بداية كل سداسي"],
                ],
            )
        else:
            add_callout(
                doc,
                "قاعدة ذهبية في تسويق Campus",
                "النمو العضوي داخل الجامعات (Word of Mouth) عبر النوادي وسفراء الطلبة هو الأقل تكلفة والأكثر مصداقية في بناء الثقة."
            )

    # =========================================================================
    # PAGES 72-74: خاتمة عامة وآفاق مستقبلية (3 صفحات)
    # =========================================================================
    next_p()
    add_chapter_banner(doc, "خاتمة عامة", "ملخص النتائج والتحديات والآفاق المستقبلية")
    add_h1(doc, "1. ملخص النتائج المحققة")
    add_body(
        doc,
        "في ختام هذه المذكرة، تمكنّا من تصميم وإنجاز النموذج الأولي (MVP) لتطبيق Campus كمنصة تواصل أكاديمي موثّقة وموجهة "
        "للجامعات الجزائرية، تجمع بين التحقق المزدوج من الهوية (بطاقة الطالب المرتبطة بـ PROGRES للطلبة، والبريد الجامعي .dz للأساتذة)، "
        "والمنشورات الأكاديمية، والدردشة الفورية، ومساعد الذكاء الاصطناعي التفاعلي Campus AI لتحليل ملفات PDF."
    )
    add_body(
        doc,
        "كما تم تعزيز الجانب التطبيقي بدراسة متكاملة لنموذج العمل التجاري (BMC) وأسس التسويق بما يتماشى مع متطلبات القرار 1275 "
        "لتحويل المشروع إلى مؤسسة ناشئة قابلة للنمو والاستدامة."
    )

    next_p()
    add_h1(doc, "2. التحديات التي واجهت المشروع")
    add_bullet(doc, "توازن الأمان وسهولة التسجيل:", "تصميم تجربة تحقق سريعة من بطاقة الطالب دون إزعاج المستخدم.")
    add_bullet(doc, "ضبط نطاق المنتج (MVP):", "تنظيف المشروع وإزالة الميزات والملفات غير الضرورية للتركيز على القيمة الأساسية فقط.")
    add_bullet(doc, "حماية الملكية الفكرية:", "عرض المذكرة ومخططاتها بأسلوب يوضح كفاءة النظام دون كشف الأسرار البرمجية أو مفاتيح الربط.")

    next_p()
    add_h1(doc, "3. الآفاق المستقبلية وخارطة الطريق")
    add_bullet(doc, "تعزيز البنية الأمنية:", "نقل مفاتيح خدمات الذكاء الاصطناعي إلى خوادم وسيطة آمنة (Cloud Functions).")
    add_bullet(doc, "إطلاق الإشعارات الفورية (Push):", "ربط إشعارات النظام بالهاتف لزيادة معدل العودة والتفاعل.")
    add_bullet(doc, "مزايا أكاديمية متقدمة:", "إضافة مجموعات دراسية حسب التخصص والدفعة ومكتبة مراجع منظمة.")
    add_bullet(doc, "الحصول على وسم Label:", "التقدم بطلب وسم مشروع مبتكر/مؤسسة ناشئة والتسجيل في حاضنات الأعمال والتمويل.")

    # =========================================================================
    # PAGES 75-80: المراجع والملاحق (6 صفحات)
    # =========================================================================
    next_p()
    add_chapter_banner(doc, "المراجع والملاحق", "قائمة المراجع المعتمدة وملحق الجداول التنظيمية")
    add_h1(doc, "قائمة المراجع والمصادر")
    refs = [
        "[1] وزارة التعليم العالي والبحث العلمي الجزائرية، القرار رقم 1275 المؤرخ في 27 سبتمبر 2022 المتعلق بآلية «شهادة – مؤسسة ناشئة / شهادة – براءة اختراع».",
        "[2] Osterwalder, A., & Pigneur, Y. (2010). Business Model Generation: A Handbook for Visionaries, Game Changers, and Challengers. Wiley.",
        "[3] Ries, E. (2011). The Lean Startup. Crown Business.",
        "[4] Kotler, P., & Keller, K. L. (2016). Marketing Management (15th ed.). Pearson.",
        "[5] Object Management Group (OMG). Unified Modeling Language (UML) Specification.",
        "[6] Google Flutter Documentation – Cross-platform mobile development. https://docs.flutter.dev",
        "[7] Google Firebase Documentation – Auth & Cloud Firestore. https://firebase.google.com/docs",
        "[8] Google ML Kit Documentation – Barcode Scanning, Text Recognition, Face Detection. https://developers.google.com/ml-kit",
        "[9] Google Gemini API Documentation – Multimodal Document Understanding. https://ai.google.dev/docs",
    ]
    for ref in refs:
        add_body(doc, ref, space_after=5)

    next_p()
    add_h1(doc, "الملحق (أ): ملخص الميزات الفعلية في النسخة النظيفة (campus2)")
    add_styled_table(
        doc,
        ["الوحدة", "الحالة", "الوصف المختصر"],
        [
            ["auth/", "فعّالة", "تسجيل الدخول، التحقق للأساتذة (.dz)، ومسح بطاقة الطالب"],
            ["posts/", "فعّالة", "الصفحة الرئيسية، إنشاء المنشورات، التعليقات، و Campus AI PDF Chat"],
            ["chat/", "فعّالة", "قائمة الرسائل الجانبية وشاشة الدردشة الفورية"],
            ["notifications/", "فعّالة", "قائمة الإشعارات الجانبية وبطاقات التفاعل"],
            ["search/", "فعّالة", "شاشة البحث مع فلترة الفئات"],
            ["profile/", "فعّالة", "الملف الشخصي، تعديل البيانات، الإعدادات، وتخصيص الثيم"],
            ["presence/", "فعّالة", "تتبع حالة الاتصال الحي (Online / Last Seen)"],
        ],
    )

    next_p()
    add_h1(doc, "الملحق (ب): قائمة التحقق من الجودة قبل المناقشة (Checklist)")
    add_styled_table(
        doc,
        ["البند", "الحالة"],
        [
            ["إدراج شعار الجامعة وأسماء اللجنة على الغلاف الرسمي", "[ ]"],
            ["التقاط وإدراج صور الشاشات الفعلية مكان الإطارات المخصصة (الفصل الثالث)", "[ ]"],
            ["إدراج رسومات مخططات UML داخل إطارات الفصل الثاني", "[ ]"],
            ["تحديث الفهرس النهائي في Word (Update Field) بعد إدراج الصور", "[ ]"],
            ["التأكد من عدم وجود أي مفاتيح API أو شيفرة سرية في الملف المطبوع", "[ ]"],
        ],
    )

    next_p()
    add_h1(doc, "الملحق (ج): نموذج أسئلة استبيان التحقق من السوق")
    add_bullet(doc, "1.", "ما التخصص والمستوى الدراسي الحالي؟")
    add_bullet(doc, "2.", "ما المنصات التي تستخدمها حالياً للتواصل الأكاديمي وتبادل ملفات المحاضرات؟")
    add_bullet(doc, "3.", "هل تواجه صعوبة في العثور على المعلومات أو التحقق من موثوقية الحسابات في المجموعات العامة؟")
    add_bullet(doc, "4.", "ما مدى حاجتك إلى مساعد ذكاء اصطناعي مدمج يلخص ويجيب عن أسئلتك من ملفات PDF مباشرة؟")
    add_bullet(doc, "5.", "هل تفضّل الانضمام إلى منصة جامعية موثّقة مخصصة لطلبة وأساتذة الجامعة فقط؟")

    next_p()
    add_h1(doc, "الملحق (د): بطاقة تعريف مختصرة بالمؤسسة الناشئة")
    add_styled_table(
        doc,
        ["البيان", "التفصيل"],
        [
            ["اسم المشروع / العلامة التجارية", "Campus"],
            ["المجال", "تكنولوجيا التعليم (EdTech) والتواصل الأكاديمي الذكي"],
            ["المشكلة", "تشتت التواصل الجامعي وغياب التوثيق وصعوبة دراسة ملفات PDF الطويلة"],
            ["الحل", "شبكة جامعية موثّقة مدمجة بمساعد Campus AI"],
            ["نموذج الإيرادات", "Freemium + باقات B2B للمؤسسات التعليمية + رعايات تعليمية"],
            ["المرحلة الحالية", "نموذج أولي فعّال (MVP) جاهز للإطلاق التجريبي"],
        ],
    )

    next_p()
    add_h1(doc, "الملحق (هـ): ملاحظات ختامية للمناقشة (Soutenance)")
    add_body(
        doc,
        "تُختتم هذه المذكرة بالتأكيد على أن الهدف الأساسي من هذا العرض هو تقديم ملف أكاديمي وتجاري متوازن يصلح للمناقشة "
        "ضمن القرار 1275، مع جاهزية كاملة لعرض حيّ (Live Demo) للتطبيق أمام لجنة المناقشة دون كشف أي أسرار تقنية أو شيفرات مصدرية."
    )
    add_callout(
        doc,
        "إجمالي عدد الصفحات المصممة",
        f"تم بناء هذه المذكرة وفق التخطيط المتفق عليه بدقة: {page_count} صفحة."
    )

    doc.save(output_path)
    print(f"Saved {output_path} with {page_count} logical pages!")


if __name__ == "__main__":
    build_memoire("/home/antigravity/campus/Campus_Memoire_AR_80p.docx")
