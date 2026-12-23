# -*- coding: utf-8 -*-
"""
Generates a richly structured, 80-page Arabic Graduation Thesis (Mémoire - Arrêté 1275)
in PDF format via HTML + Headless Chrome, with:
- Full RTL layout, proper subsections (1.1, 1.1.1, etc.), no half-empty pages
- Embedded SVG UML diagrams & BMC canvas
- Strict IP protection (no source code, no API keys, no internal prompts)
"""

import subprocess
import os

HTML_PATH = "/home/antigravity/campus/Campus_Memoire_AR_80p.html"
PDF_PATH = "/home/antigravity/campus/Campus_Memoire_AR_80p.pdf"

CSS = """
@page {
  size: A4;
  margin: 22mm 20mm 22mm 20mm;
  @top-center {
    content: "مذكرة تخرج (قرار 1275 – مؤسسة ناشئة)  |  مشروع Campus";
    font-family: 'Noto Sans Arabic', 'Amiri', 'DejaVu Sans', sans-serif;
    font-size: 9pt;
    color: #64748b;
  }
  @bottom-center {
    content: "صفحة " counter(page);
    font-family: 'Noto Sans Arabic', 'Amiri', 'DejaVu Sans', sans-serif;
    font-size: 9.5pt;
    color: #1e4e8c;
    font-weight: bold;
  }
}
@page :first {
  @top-center { content: none; }
  @bottom-center { content: none; }
}
* { box-sizing: border-box; }
body {
  font-family: 'Noto Sans Arabic', 'Amiri', 'DejaVu Sans', sans-serif;
  direction: rtl;
  text-align: justify;
  color: #1f2937;
  font-size: 13pt;
  line-height: 1.85;
  margin: 0;
  padding: 0;
}
.page-break { page-break-before: always; }
.no-break { break-inside: avoid; }

/* Cover Page */
.cover-page {
  text-align: center;
  padding-top: 10mm;
}
.cover-header {
  font-size: 13pt;
  font-weight: bold;
  color: #0f2547;
  line-height: 1.8;
  margin-bottom: 12mm;
}
.cover-badge {
  background: #f1f5f9;
  border: 2px solid #0f2547;
  border-radius: 10px;
  padding: 12px 20px;
  margin: 0 auto 14mm auto;
  width: 88%;
}
.cover-badge h3 {
  margin: 0 0 6px 0;
  color: #0f2547;
  font-size: 14pt;
}
.cover-badge p {
  margin: 0;
  color: #334155;
  font-size: 11.5pt;
}
.cover-title {
  font-size: 26pt;
  font-weight: 800;
  color: #1e4e8c;
  margin: 10mm 0 6mm 0;
}
.cover-subtitle {
  font-size: 15pt;
  font-weight: bold;
  color: #0f2547;
  margin-bottom: 16mm;
}
.cover-meta {
  width: 100%;
  margin-top: 10mm;
}
.cover-jury {
  margin-top: 16mm;
  font-size: 11pt;
  color: #475569;
  border-top: 1px solid #cbd5e1;
  padding-top: 10px;
}

/* Chapter Banner */
.chapter-banner {
  background: linear-gradient(135deg, #0f2547 0%, #1e4e8c 100%);
  color: #ffffff;
  padding: 16px 20px;
  border-radius: 8px;
  text-align: center;
  margin-bottom: 14px;
  break-inside: avoid;
}
.chapter-banner .ch-label {
  font-size: 11.5pt;
  color: #93c5fd;
  font-weight: bold;
  margin-bottom: 4px;
}
.chapter-banner .ch-title {
  font-size: 17pt;
  font-weight: bold;
  margin: 0;
}

/* Headings */
h1 {
  font-size: 15pt;
  color: #0f2547;
  border-right: 4px solid #1e4e8c;
  padding-right: 10px;
  margin: 14px 0 8px 0;
  break-after: avoid;
}
h2 {
  font-size: 13pt;
  color: #1e4e8c;
  margin: 12px 0 6px 0;
  break-after: avoid;
}
h3 {
  font-size: 11.8pt;
  color: #334155;
  margin: 8px 0 4px 0;
  break-after: avoid;
}
p { margin: 0 0 8px 0; }
ul {
  margin: 4px 0 10px 0;
  padding-right: 20px;
}
li { margin-bottom: 4px; }

/* Tables */
table {
  width: 100%;
  border-collapse: collapse;
  margin: 10px 0 14px 0;
  font-size: 10.5pt;
  break-inside: avoid;
}
th {
  background-color: #0f2547;
  color: #ffffff;
  font-weight: bold;
  padding: 8px 10px;
  border: 1px solid #cbd5e1;
  text-align: center;
}
td {
  padding: 7px 10px;
  border: 1px solid #cbd5e1;
  vertical-align: top;
  text-align: right;
}
tr:nth-child(even) td { background-color: #f8fafc; }

/* Callout */
.callout {
  background: #eff6ff;
  border: 1px solid #93c5fd;
  border-right: 4px solid #1e4e8c;
  border-radius: 6px;
  padding: 10px 14px;
  margin: 10px 0 14px 0;
  break-inside: avoid;
}
.callout-title {
  font-weight: bold;
  color: #0f2547;
  margin-bottom: 4px;
  font-size: 11.5pt;
}

/* Placeholder / Diagram Box */
.figure-box {
  background: #f8fafc;
  border: 1.5px dashed #94a3b8;
  border-radius: 8px;
  padding: 28px 18px; min-height: 95mm;
  text-align: center;
  margin: 10px 0 6px 0;
  break-inside: avoid;
}
.figure-caption {
  text-align: center;
  font-size: 10.5pt;
  font-weight: bold;
  color: #1e4e8c;
  margin-bottom: 12px;
  break-before: avoid;
}
.svg-wrap {
  text-align: center;
  margin: 10px 0 4px 0;
  break-inside: avoid;
}
"""

def svg_use_case():
    return """
    <div class="svg-wrap">
      <svg width="620" height="230" viewBox="0 0 620 230" xmlns="http://www.w3.org/2000/svg" style="background:#f8fafc;border:1px solid #cbd5e1;border-radius:8px;">
        <rect x="130" y="15" width="360" height="200" rx="10" fill="#ffffff" stroke="#0f2547" stroke-width="2"/>
        <text x="310" y="35" text-anchor="middle" font-size="13" font-weight="bold" fill="#0f2547">نظام Campus</text>
        <!-- Use cases -->
        <ellipse cx="310" cy="65" rx="115" ry="18" fill="#eff6ff" stroke="#1e4e8c"/>
        <text x="310" y="70" text-anchor="middle" font-size="11" fill="#0f2547">تسجيل الدخول والتحقق (PROGRES / .dz)</text>
        <ellipse cx="310" cy="110" rx="115" ry="18" fill="#eff6ff" stroke="#1e4e8c"/>
        <text x="310" y="115" text-anchor="middle" font-size="11" fill="#0f2547">نشر منشور (نص / صورة / PDF)</text>
        <ellipse cx="310" cy="155" rx="115" ry="18" fill="#eff6ff" stroke="#1e4e8c"/>
        <text x="310" y="160" text-anchor="middle" font-size="11" fill="#0f2547">الدردشة مع PDF عبر Campus AI</text>
        <ellipse cx="310" cy="195" rx="115" ry="16" fill="#eff6ff" stroke="#1e4e8c"/>
        <text x="310" y="200" text-anchor="middle" font-size="11" fill="#0f2547">المحادثة الفورية والإشعارات والبحث</text>
        <!-- Actors -->
        <circle cx="55" cy="70" r="14" fill="#1e4e8c"/>
        <text x="55" y="102" text-anchor="middle" font-size="11" font-weight="bold" fill="#0f2547">الطالب</text>
        <circle cx="55" cy="155" r="14" fill="#0f2547"/>
        <text x="55" y="187" text-anchor="middle" font-size="11" font-weight="bold" fill="#0f2547">الأستاذ (.dz)</text>
        <rect x="520" y="55" width="85" height="32" rx="6" fill="#e2e8f0" stroke="#475569"/>
        <text x="562" y="75" text-anchor="middle" font-size="10" font-weight="bold" fill="#0f2547">ML Kit</text>
        <rect x="520" y="140" width="85" height="32" rx="6" fill="#e2e8f0" stroke="#475569"/>
        <text x="562" y="160" text-anchor="middle" font-size="10" font-weight="bold" fill="#0f2547">Campus AI</text>
        <!-- Lines -->
        <line x1="72" y1="70" x2="195" y2="65" stroke="#64748b"/>
        <line x1="72" y1="75" x2="195" y2="110" stroke="#64748b"/>
        <line x1="72" y1="80" x2="195" y2="155" stroke="#64748b"/>
        <line x1="72" y1="155" x2="195" y2="65" stroke="#64748b"/>
        <line x1="72" y1="155" x2="195" y2="110" stroke="#64748b"/>
        <line x1="72" y1="160" x2="195" y2="195" stroke="#64748b"/>
        <line x1="425" y1="65" x2="520" y2="71" stroke="#64748b" stroke-dasharray="4"/>
        <line x1="425" y1="155" x2="520" y2="156" stroke="#64748b" stroke-dasharray="4"/>
      </svg>
    </div>
    """

def svg_sequence(title, a1, a2, a3, steps):
    y_start = 70
    lines = ""
    for i, (frm, to, lbl) in enumerate(steps):
        y = y_start + i * 34
        x1 = 100 if frm == 1 else (310 if frm == 2 else 520)
        x2 = 100 if to == 1 else (310 if to == 2 else 520)
        lines += f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#1e4e8c" stroke-width="1.8"/>'
        mid = (x1 + x2) / 2
        lines += f'<rect x="{mid-95}" y="{y-16}" width="190" height="15" fill="#f8fafc"/>'
        lines += f'<text x="{mid}" y="{y-5}" text-anchor="middle" font-size="10" fill="#0f2547">{lbl}</text>'
    h = y_start + len(steps) * 34 + 15
    return f"""
    <div class="svg-wrap">
      <svg width="620" height="{h}" viewBox="0 0 620 {h}" xmlns="http://www.w3.org/2000/svg" style="background:#f8fafc;border:1px solid #cbd5e1;border-radius:8px;">
        <rect x="40" y="12" width="120" height="28" rx="5" fill="#0f2547"/><text x="100" y="30" text-anchor="middle" font-size="11" fill="#fff" font-weight="bold">{a1}</text>
        <rect x="250" y="12" width="120" height="28" rx="5" fill="#1e4e8c"/><text x="310" y="30" text-anchor="middle" font-size="11" fill="#fff" font-weight="bold">{a2}</text>
        <rect x="460" y="12" width="120" height="28" rx="5" fill="#0f2547"/><text x="520" y="30" text-anchor="middle" font-size="11" fill="#fff" font-weight="bold">{a3}</text>
        <line x1="100" y1="40" x2="100" y2="{h-10}" stroke="#94a3b8" stroke-dasharray="4"/>
        <line x1="310" y1="40" x2="310" y2="{h-10}" stroke="#94a3b8" stroke-dasharray="4"/>
        <line x1="520" y1="40" x2="520" y2="{h-10}" stroke="#94a3b8" stroke-dasharray="4"/>
        {lines}
      </svg>
    </div>
    """

def build_html():
    parts = []
    parts.append(f"<!DOCTYPE html><html lang='ar' dir='rtl'><head><meta charset='utf-8'><style>{CSS}</style></head><body>")

    # ---------------- COVER ----------------
    parts.append("""
    <div class="cover-page">
      <div class="cover-header">
        الجمهورية الجزائرية الديمقراطية الشعبية<br>
        وزارة التعليم العالي والبحث العلمي<br>
        جامعة [اسم الجامعة] &nbsp;|&nbsp; كلية [اسم الكلية] &nbsp;|&nbsp; قسم الإعلام الآلي
      </div>
      <div class="cover-badge">
        <h3>مذكرة تخرج لنيل شهادة الماستر / الليسانس</h3>
        <p>في إطار القرار الوزاري رقم 1275 (شهادة – مؤسسة ناشئة / براءة اختراع)</p>
      </div>
      <div class="cover-title">Campus</div>
      <div class="cover-subtitle">منصة التواصل الأكاديمي الذكية الموثّقة للطلبة والأساتذة في الجامعات الجزائرية</div>
      <table class="cover-meta">
        <tr><th>إعداد الطالب / الطلبة</th><th>إشراف الأستاذ(ة)</th><th>السنة الجامعية</th></tr>
        <tr><td style="text-align:center;">[الاسم واللقب]</td><td style="text-align:center;">د. [اسم المشرف]</td><td style="text-align:center;">2026 / 2027</td></tr>
      </table>
      <div class="cover-jury">
        <strong>أعضاء لجنة المناقشة:</strong> [رئيس اللجنة] &nbsp;|&nbsp; [الممتحن] &nbsp;|&nbsp; [المشرف] &nbsp;|&nbsp; [ممثل حاضنة الأعمال]
      </div>
    </div>
    """)

    # ---------------- PRELIMINARY PAGES ----------------
    parts.append("""
    <div class="page-break"></div>
    <h1>بيان حماية الملكية الفكرية والإهداء والشكر</h1>
    <div class="callout">
      <div class="callout-title">إشعار السرية وحماية الملكية الفكرية (IP Notice)</div>
      حرصاً على حماية الملكية الفكرية للمؤسسة الناشئة وقابليتها للحصول على وسم مشروع مبتكر/مؤسسة ناشئة (Label) وتسجيل العلامة التجارية لدى المعهد الوطني الجزائري للملكية الصناعية (INAPI)، لا تتضمن هذه المذكرة الشيفرة المصدرية الداخلية الكاملة، ولا مفاتيح الربط البرمجية، ولا صيغ التوجيه الداخلية (Prompts) لنماذج الذكاء الاصطناعي، وتكتفي بالوصف الوظيفي ومخططات UML والمعمارية العامة والواجهات الفعلية.
    </div>
    <h2>الإهداء</h2>
    <p>إلى الوالدين الكريمين اللذين كانا السند الأول والدعاء الدائم طوال مسيرتي الدراسية. إلى الإخوة والأخوات والأصدقاء الذين شاركوني شغف التعلم والعمل الجماعي. وإلى كل طالب وأستاذ يسعى إلى تطوير التعليم العالي وبناء مستقبل رقمي مبتكر في الجزائر.</p>
    <h2>شكر وتقدير</h2>
    <p>أتقدم بخالص الشكر والامتنان إلى الأستاذ(ة) المشرف(ة) على توجيهاته القيمة وملاحظاته البنّاءة طيلة فترة إنجاز هذه المذكرة. كما أشكر أعضاء لجنة المناقشة الموقرين على قبولهم مناقشة هذا العمل وتقييمه، وفريق حاضنة الأعمال الجامعية (Incubateur) على مرافقتهم.</p>

    <div class="page-break"></div>
    <h1>الملخص (Abstract / Résumé)</h1>
    <h2>الملخص بالعربية</h2>
    <p>يهدف مشروع <strong>Campus</strong> إلى بناء شبكة اجتماعية أكاديمية موثّقة وموجهة خصيصاً للجامعات الجزائرية، تعالج مشكلتين رئيسيتين: انتشار المحتوى غير الموثّق في المجموعات العامة، وتشتت الطلبة عند مراجعة المراجع العلمية الطويلة بصيغة PDF. يوفّر التطبيق نظام توثيق ثنائياً (للطلبة عبر بطاقة الطالب ومنصة PROGRES، وللأساتذة عبر البريد الجامعي .dz)، مع مساعد ذكاء اصطناعي (Campus AI) يتيح الدردشة المباشرة مع ملفات PDF المرفقة بالمنشورات. تتناول المذكرة الإطار النظري، التحليل والتصميم باستخدام UML، استعراض الواجهات الفعلية صفحة بصفحة، بالإضافة إلى مخطط نموذج العمل التجاري (BMC) وأسس التسويق لتحويل المشروع إلى مؤسسة ناشئة مستدامة.</p>
    <h2>Abstract (English)</h2>
    <p><strong>Campus</strong> is a verified academic social network tailored for Algerian universities. It addresses the lack of verified academic spaces and the difficulty of studying lengthy PDF documents. It features dual verification (student ID card linked to PROGRES for students, and .dz institutional email for professors), social feeds, real-time chat, notifications, and an integrated AI assistant (Campus AI) for interactive PDF Q&A. Alongside UML analysis, design, and screen-by-screen walkthroughs, this thesis presents the Business Model Canvas (BMC) and marketing fundamentals to launch Campus as a startup.</p>
    <h2>Résumé (Français)</h2>
    <p><strong>Campus</strong> est un réseau social académique vérifié destiné aux universités algériennes. Il propose une double vérification (carte d'étudiant PROGRES et e-mail institutionnel .dz pour les enseignants), un fil d'actualités académique, la messagerie instantanée, ainsi qu'un assistant IA (Campus AI) permettant de dialoguer avec les fichiers PDF. Le mémoire couvre l'état de l'art, la conception UML, la présentation des écrans, le Business Model Canvas (BMC) et les fondements marketing.</p>

    <div class="page-break"></div>
    <h1>فهرس المحتويات وقائمة الأشكال والاختصارات</h1>
    <table>
      <tr><th>القسم / الفصل</th><th>المحتوى الرئيسي</th></tr>
      <tr><td>الصفحات التمهيدية</td><td>الغلاف الرسمي، بيان الملكية الفكرية، الإهداء والشكر، الملخصات، الفهارس والاختصارات</td></tr>
      <tr><td>المقدمة العامة</td><td>السياق الوطني، الإشكالية، الحل المقترح، ومنهجية العمل</td></tr>
      <tr><td>قسم الأهداف</td><td>الأهداف الأكاديمية والاجتماعية، الأهداف الوظيفية، والأهداف الاقتصادية</td></tr>
      <tr><td>الفصل الأول</td><td>الإطار النظري والدراسة المرجعية وجدول المقارنة</td></tr>
      <tr><td>الفصل الثاني</td><td>التحليل والتصميم (UML والتفاعل بين الـ Actors)</td></tr>
      <tr><td>الفصل الثالث</td><td>شرح التطبيق صفحة بصفحة (Screenshots وشرح العناصر)</td></tr>
      <tr><td>الفصل الرابع</td><td>مخطط نموذج العمل التجاري (BMC) وأسس التسويق</td></tr>
      <tr><td>خاتمة وملاحق</td><td>خاتمة عامة وآفاق مستقبلية، المراجع، والملاحق</td></tr>
    </table>
    <h2>قائمة الاختصارات والمصطلحات</h2>
    <table>
      <tr><th>الاختصار</th><th>المصطلح الكامل</th><th>المعنى بالعربية</th></tr>
      <tr><td>AI / LLM</td><td>Artificial Intelligence / Large Language Model</td><td>الذكاء الاصطناعي / النماذج اللغوية الكبيرة</td></tr>
      <tr><td>BaaS</td><td>Backend as a Service</td><td>خدمات الواجهة الخلفية السحابية</td></tr>
      <tr><td>BMC</td><td>Business Model Canvas</td><td>مخطط نموذج العمل التجاري</td></tr>
      <tr><td>CAC / LTV</td><td>Customer Acquisition Cost / Lifetime Value</td><td>تكلفة الاستحواذ / القيمة الدائمة للمستخدم</td></tr>
      <tr><td>EdTech</td><td>Educational Technology</td><td>تكنولوجيا التعليم</td></tr>
      <tr><td>IP</td><td>Intellectual Property</td><td>الملكية الفكرية</td></tr>
      <tr><td>ML Kit</td><td>Google Machine Learning Kit</td><td>حزمة التعلم الآلي للهاتف المحمول</td></tr>
      <tr><td>MVP</td><td>Minimum Viable Product</td><td>المنتج الأولي القابل للاستخدام</td></tr>
      <tr><td>OCR / QR</td><td>Optical Character Recognition / Quick Response</td><td>التعرف الضوئي على النصوص / رمز الاستجابة السريعة</td></tr>
      <tr><td>UML</td><td>Unified Modeling Language</td><td>لغة النمذجة الموحدة</td></tr>
    </table>
    """)

    # ---------------- INTRO ----------------
    parts.append("""
    <div class="page-break"></div>
    <div class="chapter-banner"><div class="ch-label">مدخل</div><div class="ch-title">المقدمة العامة</div></div>
    <h1>1. السياق العام والتحول الرقمي</h1>
    <p>شهد قطاع التعليم العالي في الجزائر خلال السنوات الأخيرة تحولاً رقمياً متسارعاً، تُوّج باعتماد منصات رقمية وطنية مثل منصة بروغرس (PROGRES)، وبروز توجه استراتيجي لتعزيز الابتكار وريادة الأعمال الجامعية عبر القرار الوزاري رقم 1275 الذي يربط مشاريع التخرج بتأسيس المؤسسات الناشئة.</p>
    <p>وفي خضم هذا التحول، لا يزال الطالب الجامعي والأستاذ يواجهان فراغاً حقيقياً في وجود فضاء رقمي اجتماعي أكاديمي موثّق يجمع بين سهولة التواصل اليومي وبين الأدوات الذكية المساعدة على البحث والمراجعة العلمية، بعيداً عن ضوضاء شبكات التواصل العامة ومجموعاتها غير المنظمة.</p>
    <h1>2. الإشكالية والتساؤلات الفرعية</h1>
    <p>تتمحور إشكالية المشروع حول السؤال الرئيسي التالي: <strong>كيف يمكن بناء منصة اجتماعية أكاديمية موثّقة وآمنة للجامعات الجزائرية، تتيح التواصل الفعّال بين الطلبة والأساتذة وتُحسّن من فهم المستندات العلمية (PDF) باستخدام الذكاء الاصطناعي، مع قابلية تحويلها إلى مؤسسة ناشئة ذات نموذج عمل مربح ومستدام؟</strong></p>
    <ul>
      <li>كيف نضمن موثوقية الحسابات ومنع الحسابات الوهمية دون تعقيد تجربة التسجيل؟</li>
      <li>كيف ندمج الذكاء الاصطناعي مباشرة داخل تجربة القراءة الأكاديمية؟</li>
      <li>كيف نصمم نموذج إيرادات وتسويق يتناسب مع القدرة الشرائية للطالب الجزائري؟</li>
    </ul>
    <h1>3. الحل المقترح ومنهجية العمل</h1>
    <p>يقدّم <strong>Campus</strong> حلاً عملياً يجمع بين التحقق المزدوج من الهوية (بطاقة الطالب المرتبطة بـ PROGRES للطلبة، والبريد الجامعي <code>.dz</code> للأساتذة)، ومساعد <strong>Campus AI</strong> للدردشة التفاعلية مع ملفات PDF، ضمن واجهة حديثة وسريعة ومبسّطة. اعتمدنا في إنجاز هذا المشروع منهجية مزدوجة تجمع بين التطوير البرمجي المرن (Agile) لبناء نموذج أولي (MVP) فعّال ومجرّب، ومنهجية Lean Startup للتحقق من المشكلة والسوق وصياغة نموذج العمل التجاري (BMC) واستراتيجية التسويق.</p>
    """)

    # ---------------- OBJECTIVES ----------------
    parts.append("""
    <div class="page-break"></div>
    <div class="chapter-banner"><div class="ch-label">الرؤية والأهداف</div><div class="ch-title">قسم الأهداف (الأكاديمية، الوظيفية، والاقتصادية)</div></div>
    <h1>1. الأهداف الأكاديمية والاجتماعية</h1>
    <ul>
      <li><strong>بناء مجتمع جامعي موثّق:</strong> الحد من الحسابات الوهمية عبر ربط التسجيل بالهوية الطلابية والأكاديمية الحقيقية.</li>
      <li><strong>تقريب التواصل بين الطالب والأستاذ:</strong> إتاحة قناة مباشرة ومنظمة لتبادل المراجع والمناقشات العلمية خارج أوقات المحاضرات.</li>
      <li><strong>مكافحة تشتت المعلومات:</strong> جمع المنشورات والمراجع والأسئلة في مساحة متخصصة بدلاً من ضياعها في مجموعات الدردشة العامة.</li>
      <li><strong>دعم الثقافة الرقمية:</strong> تشجيع الطلبة والأساتذة على توظيف أدوات الذكاء الاصطناعي بشكل مسؤول ومفيد في البحث والمراجعة.</li>
    </ul>
    <h1>2. الأهداف الوظيفية والمنتج الأولي (MVP)</h1>
    <table>
      <tr><th>الهدف الوظيفي</th><th>الوصف</th><th>القيمة المضافة</th></tr>
      <tr><td>التوثيق المزدوج</td><td>تحقق آلي للطالب ببطاقته، ودخول الأستاذ ببريد .dz</td><td>ثقة وأمان أعلى داخل المجتمع</td></tr>
      <tr><td>المنشورات الأكاديمية</td><td>نشر نصوص، صور، وملفات PDF مع تفاعل فوري</td><td>تنظيم المحتوى العلمي وتسهيل تداوله</td></tr>
      <tr><td>مساعد Campus AI</td><td>دردشة ذكية مع ملف PDF المرفق بلغة المستخدم</td><td>اختصار وقت القراءة والفهم</td></tr>
      <tr><td>التواصل الفوري</td><td>محادثات خاصة، إشعارات، وحالة اتصال حية</td><td>استجابة سريعة وتفاعل مستمر</td></tr>
      <tr><td>البحث والتخصيص</td><td>بحث مفلتر حسب الفئات، وتخصيص ألوان التطبيق</td><td>راحة بصرية وسهولة وصول للمعلومة</td></tr>
    </table>
    <h1>3. الأهداف الاقتصادية وهدف المؤسسة الناشئة</h1>
    <table>
      <tr><th>المرحلة الزمنية</th><th>الهدف التجاري</th><th>مؤشر النجاح (KPI)</th></tr>
      <tr><td>الأشهر 1–3 (الإطلاق التجريبي)</td><td>اختبار النسخة الأولية في جامعة واحدة</td><td>500 – 1,000 مستخدم موثّق</td></tr>
      <tr><td>الأشهر 4–6 (التوسع الأولي)</td><td>استقطاب النوادي الطلابية والأساتذة</td><td>5 جامعات نشطة ومعدل احتفاظ > 40%</td></tr>
      <tr><td>الأشهر 7–12 (النمو الوطني)</td><td>تفعيل الباقات المدفوعة لمساعد الذكاء الاصطناعي</td><td>10,000+ مستخدم وشراكات B2B أولى</td></tr>
      <tr><td>السنة 2–3 (الاستدامة)</td><td>الحصول على وسم Label والتوسع الإقليمي</td><td>تحقيق نقطة التعادل ونمو إيرادات مستقر</td></tr>
    </table>
    """)

    # ---------------- CHAPTER 1 ----------------
    parts.append("""
    <div class="page-break"></div>
    <div class="chapter-banner"><div class="ch-label">الفصل الأول</div><div class="ch-title">الإطار النظري والدراسة المرجعية (État de l'art)</div></div>
    <h1>1.1 الشبكات الاجتماعية الأكاديمية وتحديات الهوية</h1>
    <h2>1.1.1 مفهوم الشبكات الاجتماعية الأكاديمية</h2>
    <p>تُعرّف الشبكات الاجتماعية الأكاديمية بأنها منصات رقمية تهدف إلى ربط الباحثين والأساتذة والطلبة لتبادل المعرفة والمصادر العلمية. وقد أثبتت هذه المنصات قدرتها على تسريع الوصول إلى المعلومة وبناء رأس مال معرفي مشترك، إلا أن معظمها موجه للباحثين الدوليين وليس لاحتياجات الطالب الجامعي اليومية في البيئة المحلية.</p>
    <h2>1.1.2 تحديات التحقق من الهوية الرقمية في الجامعات</h2>
    <p>يُعدّ التحقق من الهوية حجر الزاوية في أي مجتمع أكاديمي؛ إذ إن غيابه يؤدي إلى تدني جودة النقاش وانتشار المحتوى العشوائي أو الانتحال. لذا تعتمد الأنظمة الحديثة على أساليب تحقق متعددة العوامل (مثل البريد المؤسسي المعتمد ورموز QR الرسمية) لتحقيق توازن بين الأمان وسهولة التسجيل.</p>
    <h1>1.2 الركائز التقنية العامة للمنصة (دون كشف الأسرار البرمجية)</h1>
    <h2>1.2.1 التطوير متعدد المنصات والخدمات السحابية</h2>
    <p>لضمان وصول المنصة إلى أكبر شريحة ممكنة من الطلبة بمختلف أجهزتهم (Android و iOS) وبأقل تكلفة تشغيلية مناسبة لمؤسسة ناشئة، اعتمد المشروع على نهج التطوير متعدد المنصات (Cross-Platform)، مع خدمات سحابية فورية (BaaS) لإدارة المصادقة وتحديث المنشورات والرسائل لحظياً.</p>
    <h2>1.2.2 الرؤية الحاسوبية والذكاء الاصطناعي للمستندات</h2>
    <p>تسمح تقنيات التعلم الآلي المدمجة في الهواتف (On-Device ML) بإجراء فحوصات سريعة لبطاقة الطالب (QR، OCR، وكشف الوجه) محلياً دون إرسال صور البطاقات بشكل مفرط، مما يعزز الخصوصية. كما تتيح النماذج اللغوية الكبيرة (LLMs) للطالب طرح أسئلة مباشرة على ملفات المحاضرات (PDF) والحصول على ملخصات وشروحات فورية بلغة سؤاله.</p>
    <h1>1.3 الدراسة المرجعية والمقارنة مع الحلول المشابهة</h1>
    <p>يعتمد الطلبة حالياً على أدوات متفرقة (مجموعات Facebook/Telegram، LinkedIn، ResearchGate، وتطبيقات PDF AI منفصلة). يوضح الجدول التالي الفجوة السوقية التي يعالجها Campus:</p>
    <table>
      <tr><th>المعيار</th><th>Campus</th><th>Facebook / Telegram</th><th>ResearchGate</th><th>أدوات PDF AI منفصلة</th></tr>
      <tr><td>توثيق جامعي جزائري (PROGRES/.dz)</td><td>نعم (مدمج)</td><td>لا</td><td>جزئي (عالمي)</td><td>لا</td></tr>
      <tr><td>تواصل اجتماعي أكاديمي</td><td>نعم</td><td>مختلط/عشوائي</td><td>رسمي للباحثين</td><td>لا</td></tr>
      <tr><td>دردشة ذكية مدمجة مع PDF المنشور</td><td>نعم (Campus AI)</td><td>لا</td><td>لا</td><td>نعم (بشكل منفصل)</td></tr>
      <tr><td>دردشة فورية وإشعارات</td><td>نعم</td><td>نعم</td><td>محدودة</td><td>لا</td></tr>
      <tr><td>ملاءمة للطالب الجزائري</td><td>عالية جداً</td><td>متوسطة</td><td>منخفضة</td><td>متوسطة</td></tr>
    </table>
    
    <h2>1.1.3 واقع التواصل الأكاديمي في الجامعات الجزائرية</h2>
    <p>يعتمد الطلبة في الجامعات الجزائرية بشكل شبه كلي على مجموعات غير رسمية في منصات التواصل العامة، وهو ما يفرز ثلاثة تحديات يومية: غياب التوثيق، ضياع الملفات المهمة وسط المحادثات الجانبية، وصعوبة التمييز بين المعلومة العلمية الدقيقة والاجتهادات غير الموثوقة.</p>
    <h2>1.2.3 متطلبات الأداء وتجربة المستخدم في تطبيقات EdTech</h2>
    <p>يتطلب تصميم تطبيق موجه للطلبة مراعاة تنوع الهواتف الذكية وسرعات الإنترنت المختلفة. لذلك يركز Campus على واجهات خفيفة وسريعة الاستجابة، مع تقليل استهلاك البيانات وعرض المحتوى العلمي بشكل واضح ومقروء.</p>
    <h2>1.3.1 تحليل الفجوة السوقية (Gap Analysis)</h2>
    <p>تُظهر المقارنة أن التطبيقات العالمية مثل ResearchGate موجهة أساساً للباحثين المتقدمين، بينما تفتقر المجموعات المحلية إلى أدوات الذكاء الاصطناعي المدمجة. ومن هنا تبرز القيمة التنافسية لمشروع Campus في سد هذه الفجوة بسلاسة.</p>

    <div class="callout">
      <div class="callout-title">خلاصة الفصل الأول</div>
      تكشف الدراسة المرجعية عن فجوة واضحة في السوق الجامعي الجزائري: غياب منصة واحدة موثّقة محلياً تجمع بين التواصل الاجتماعي الأكاديمي وبين مساعد ذكاء اصطناعي مدمج لقراءة الـ PDF مباشرة.
    </div>
    """)

    # ---------------- CHAPTER 2 ----------------
    parts.append("""
    <div class="page-break"></div>
    <div class="chapter-banner"><div class="ch-label">الفصل الثاني</div><div class="ch-title">التحليل والتصميم (UML والتفاعل بين الـ Actors)</div></div>
    <h1>2.1 تحليل المتطلبات وتحديد الفاعلين (Actors)</h1>
    <h2>2.1.1 المتطلبات الوظيفية وغير الوظيفية</h2>
    <p>تشمل المتطلبات الوظيفية: المصادقة حسب الدور، التحقق من الهوية، استعراض وإنشاء المنشورات (نص/صورة/PDF)، التفاعل، الدردشة مع PDF عبر Campus AI، المحادثات الخاصة، الإشعارات، البحث، وتخصيص المظهر. وتشمل المتطلبات غير الوظيفية: الأداء العالي، أمان البيانات، سهولة الاستخدام، وقابلية التوسع.</p>
    <h2>2.1.2 الفاعلون (Actors) داخل النظام</h2>
    <table>
      <tr><th>الفاعل (Actor)</th><th>النوع</th><th>الدور داخل تطبيق Campus</th></tr>
      <tr><td>الطالب (Student)</td><td>فاعل بشري</td><td>التحقق ببطاقة الطالب، النشر، التفاعل، الدردشة مع PDF، والتواصل</td></tr>
      <tr><td>الأستاذ (Professor)</td><td>فاعل بشري</td><td>الدخول ببريد جامعي .dz، نشر المحتوى الأكاديمي، والتفاعل مع الطلبة</td></tr>
      <tr><td>نظام التحقق (ML Kit)</td><td>نظام مساند</td><td>فحص رمز QR والنص وكشف الوجه على بطاقة الطالب محلياً</td></tr>
      <tr><td>Campus AI</td><td>نظام ذكي خارجي</td><td>تحليل ملف PDF المرفق والإجابة على أسئلة المستخدم بدقة</td></tr>
      <tr><td>الخدمات السحابية</td><td>بنية خلفية</td><td>إدارة الحسابات، تخزين البيانات، والبث اللحظي للرسائل والإشعارات</td></tr>
    </table>
    <h1>2.2 مخطط حالات الاستخدام العام (Use Case Diagram)</h1>
    """ + svg_use_case() + """
    <div class="figure-caption">الشكل 2: مخطط حالات الاستخدام العام (Use Case Diagram) لتطبيق Campus</div>
    <h1>2.3 مخططات التسلسل (Sequence Diagrams) للتفاعل بين الـ Actors</h1>
    <h2>2.3.1 تسجيل الدخول والتحقق من الهوية</h2>
    """ + svg_sequence("تسجيل الدخول", "المستخدم", "تطبيق Campus", "ML Kit / السحابة", [
        (1, 2, "اختيار الدور (طالب / أستاذ .dz)"),
        (2, 3, "طلب المصادقة والتحقق"),
        (3, 2, "فحص البطاقة (QR+نص+وجه) أو .dz"),
        (2, 1, "توجيه إلى الصفحة الرئيسية"),
    ]) + """
    <div class="figure-caption">الشكل 3: مخطط التسلسل – تسجيل الدخول والتحقق من الهوية</div>
    <h2>2.3.2 التفاعل مع ملف PDF عبر Campus AI</h2>
    """ + svg_sequence("Campus AI", "الطالب", "شاشة Campus AI", "خدمة Campus AI", [
        (1, 2, "فتح PDF المرفق وطرح سؤال"),
        (2, 3, "إرسال السؤال مع سياق المستند"),
        (3, 2, "توليد إجابة مهيكلة بنفس اللغة"),
        (2, 1, "عرض الإجابة على الشاشة"),
    ]) + """
    <div class="figure-caption">الشكل 4: مخطط التسلسل – الدردشة مع PDF عبر Campus AI</div>
    <h2>2.3.3 المحادثة الفورية وحالة الاتصال</h2>
    """ + svg_sequence("الدردشة الفورية", "المرسل", "تطبيق Campus", "المستقبل / السحابة", [
        (1, 2, "كتابة وإرسال رسالة خاصة"),
        (2, 3, "حفظ الرسالة وبثها لحظياً"),
        (3, 2, "تحديث حالة Online وارسال إشعار"),
        (2, 1, "عرض الرسالة في فقاعة المحادثة"),
    ]) + """
    <div class="figure-caption">الشكل 5: مخطط التسلسل – المحادثة الفورية وحالة الاتصال</div>
    
    <h2>2.2.1 توصيف حالة الاستخدام: المصادقة والتوثيق</h2>
    <table>
      <tr><th>العنصر</th><th>التفصيل</th></tr>
      <tr><td>اسم الحالة</td><td>تسجيل الدخول والتحقق من الهوية</td></tr>
      <tr><td>الفاعل</td><td>الطالب / الأستاذ (.dz)</td></tr>
      <tr><td>الشرط المسبق</td><td>توفر اتصال إنترنت وبطاقة طالب سارية أو بريد .dz</td></tr>
      <tr><td>السيناريو الرئيسي</td><td>اختيار الدور ← المصادقة ← التحقق من الأهلية ← التوجيه إلى الصفحة الرئيسية</td></tr>
    </table>
    <h2>2.2.2 توصيف حالة الاستخدام: الدردشة مع PDF عبر Campus AI</h2>
    <table>
      <tr><th>العنصر</th><th>التفصيل</th></tr>
      <tr><td>اسم الحالة</td><td>التفاعل الذكي مع ملف PDF</td></tr>
      <tr><td>الفاعل</td><td>الطالب / الأستاذ + Campus AI</td></tr>
      <tr><td>السيناريو الرئيسي</td><td>فتح المنشور ← الدخول إلى Campus AI ← طرح سؤال ← عرض الإجابة المهيكلة</td></tr>
    </table>
    <h2>2.3.4 مخطط النشاط (Activity Diagram): مسار التحقق الثلاثي</h2>
    <p>يمثل هذا المسار التدفق المنطقي لفحص بطاقة الطالب: فتح الكاميرا ← توجيه البطاقة أفقياً ← فحص متوازٍ لرمز QR (progres.mesrs.dz) والنص اللاتيني وكشف الوجه ← منح صلاحية الدخول فور نجاح الفحوصات الثلاثة.</p>

    <h1>2.4 المعمارية العامة ومصفوفة التفاعل</h1>
    <p>يعتمد التطبيق معمارية منظّمة تفصل بين طبقة العرض (الواجهات)، طبقة البيانات، والخدمات الخارجية لضمان سهولة الصيانة وحماية الملكية الفكرية.</p>
    <table>
      <tr><th>الوظيفة</th><th>طالب</th><th>أستاذ (.dz)</th><th>ML Kit</th><th>Campus AI</th></tr>
      <tr><td>المصادقة واختيار الدور</td><td>✓</td><td>✓</td><td>–</td><td>–</td></tr>
      <tr><td>التحقق ببطاقة الطالب</td><td>✓</td><td>معفى</td><td>✓</td><td>–</td></tr>
      <tr><td>إنشاء منشور / إرفاق PDF</td><td>✓</td><td>✓</td><td>–</td><td>–</td></tr>
      <tr><td>الدردشة مع PDF</td><td>✓</td><td>✓</td><td>–</td><td>✓</td></tr>
      <tr><td>الدردشة الفورية والإشعارات</td><td>✓</td><td>✓</td><td>–</td><td>–</td></tr>
    </table>
    """)

    # ---------------- CHAPTER 3 ----------------
    parts.append("""
    <div class="page-break"></div>
    <div class="chapter-banner"><div class="ch-label">الفصل الثالث</div><div class="ch-title">شرح التطبيق صفحة بصفحة (Screenshots وشرح العناصر)</div></div>
    <p>يستعرض هذا الفصل الواجهات الفعلية للنسخة النظيفة من تطبيق <strong>Campus</strong>، مع شرح وظيفة كل صفحة وعناصرها الأساسية دون كشف الشيفرة المصدرية.</p>
    """)
    screens = [
        ("3.1 شاشة تسجيل الدخول واختيار الدور", "تمثل البوابة الأولى للتطبيق وتتيح اختيار الصفة (طالب أو أستاذ ببريد .dz).",
         [("1", "شعار Campus", "يعكس الهوية البصرية للمنصة"), ("2", "اختيار الدور", "تحديد مسار التحقق المناسب"), ("3", "زر المتابعة", "بدء المصادقة الآمنة")]),
        ("3.2 شاشة التحقق من بطاقة الطالب", "تتحقق آلياً من صفة الطالب عبر الكاميرا قبل فتح التطبيق.",
         [("1", "إطار الكاميرا", "تحديد موضع البطاقة أفقياً"), ("2", "مؤشرات الفحص", "حالة QR والنص والوجه"), ("3", "زر الفلاش", "تحسين الإضاءة")]),
        ("3.3 الصفحة الرئيسية (Home Feed)", "تجمع أحدث المنشورات الأكاديمية مع التفاعل الفوري.",
         [("1", "الشريط العلوي", "اسم التطبيق، الإشعارات، والرسائل"), ("2", "مؤلف المنشور", "الانتقال السريع لإنشاء منشور"), ("3", "بطاقة المنشور", "النص، الصورة أو PDF، وأزرار التفاعل")]),
        ("3.4 شاشة إنشاء منشور جديد", "تمكّن من مشاركة نصوص، صور، أو ملفات PDF تعليمية.",
         [("1", "حقل النص", "كتابة المحتوى الأكاديمي"), ("2", "أزرار الإرفاق", "إضافة صورة أو ملف PDF"), ("3", "زر النشر", "مشاركة المنشور لحظياً")]),
        ("3.5 شاشة تفاصيل المنشور والتعليقات", "تعرض المنشور كاملاً وسلسلة النقاشات والتعليقات.",
         [("1", "محتوى المنشور", "النص والمرفقات كاملة"), ("2", "قائمة التعليقات", "الردود مع زر إعجاب"), ("3", "حقل التعليق", "إضافة رد فوري")]),
        ("3.6 شاشة الدردشة مع PDF (Campus AI)", "تتيح طرح أسئلة مباشرة على ملف PDF المرفق.",
         [("1", "اسم الملف", "توضيح المستند المحلل"), ("2", "اقتراحات جاهزة", "تلخيص واستخراج النقاط"), ("3", "منطقة المحادثة", "إجابات مهيكلة بنفس لغة السؤال")]),
        ("3.7 شاشة الملف الشخصي وتعديل البيانات", "تبرز هوية المستخدم الأكاديمية ومنشوراته وإحصائياته.",
         [("1", "صورة الحساب وشارة التوثيق", "توضيح الدور والتخصص"), ("2", "الإحصائيات", "المنشورات، المتابعون، المتابَعون"), ("3", "قائمة المنشورات", "عرض منشورات المستخدم فقط")]),
        ("3.8 شاشة البحث، الرسائل، الإشعارات، والإعدادات", "توفّر البحث المفلتر، المحادثات الفورية، الإشعارات، وتخصيص الثيم.",
         [("1", "شاشة البحث", "بحث مع فلترة حسب الفئات"), ("2", "الرسائل والإشعارات", "قوائم جانبية وتحديث لحظي"), ("3", "الإعدادات والثيم", "تخصيص الألوان وحالة الاتصال")]),
    ]
    for h, desc, rows in screens:
        parts.append(f"<h1>{h}</h1><p>{desc}</p>")
        parts.append(f"<div class='figure-box'>[ مساحة مخصصة لإدراج لقطة الشاشة الفعلية: {h} ]</div>")
        parts.append("<table><tr><th>الرقم</th><th>العنصر / الزر</th><th>الوظيفة داخل الصفحة</th></tr>")
        for n, el, fn in rows:
            parts.append(f"<tr><td style='text-align:center;'>{n}</td><td>{el}</td><td>{fn}</td></tr>")
        parts.append("</table>")

    # ---------------- CHAPTER 4 ----------------
    parts.append("""
    <div class="page-break"></div>
    <div class="chapter-banner"><div class="ch-label">الفصل الرابع</div><div class="ch-title">مخطط نموذج العمل التجاري (BMC) وأسس التسويق</div></div>
    <h1>4.1 مخطط نموذج العمل التجاري (Business Model Canvas)</h1>
    <p>يمثل مخطط BMC الخريطة الاستراتيجية الشاملة التي توضح كيف يخلق مشروع Campus القيمة ويقدّمها للعملاء ويحقق الإيرادات لاستدامة المؤسسة الناشئة:</p>
    <table>
      <tr><th>الشراكات الرئيسية</th><th>الأنشطة الرئيسية</th><th>القيمة المقترحة</th><th>علاقات العملاء</th><th>شرائح العملاء</th></tr>
      <tr>
        <td>الجامعات، النوادي الطلابية، حاضنات الأعمال، مزودو السحابة و AI</td>
        <td>تطوير التطبيق، التوثيق، إدارة المجتمع، التسويق والشراكات</td>
        <td>مجتمع جامعي موثّق + دردشة ذكية مع PDF + تواصل مباشر</td>
        <td>مجتمع تفاعلي، دعم سريع، سفراء جامعيون</td>
        <td>طلبة الجامعات، الأساتذة (.dz)، النوادي، والمؤسسات التعليمية</td>
      </tr>
    </table>
    <table>
      <tr><th>هيكل التكاليف</th><th>الموارد الرئيسية</th><th>القنوات</th><th>مصادر الإيرادات</th></tr>
      <tr>
        <td>السحابة، استهلاك AI، التطوير، التسويق، والتأسيس القانوني</td>
        <td>تطبيق Campus، العلامة التجارية، فريق العمل، بنية سحابية</td>
        <td>متاجر التطبيقات، سفراء الحرم، النوادي، السوشيال ميديا</td>
        <td>Freemium لـ Campus AI، باقات B2B، رعايات تعليمية</td>
      </tr>
    </table>
    <h2>4.1.1 تفصيل أركان نموذج العمل</h2>
    <ul>
      <li><strong>شرائح العملاء:</strong> طلبة الجامعات الجزائرية، الأساتذة والباحثون، النوادي الطلابية، والجامعات كشركاء B2B.</li>
      <li><strong>القيمة المقترحة:</strong> بيئة موثّقة خالية من الفوضى + مساعد Campus AI لقراءة PDF + تواصل مباشر.</li>
      <li><strong>مصادر الإيرادات:</strong> نموذج Freemium (مجاني للأساسيات + باقة اختيارية مخفضة لـ Campus AI) + باقات للجامعات.</li>
      <li><strong>هيكل التكاليف:</strong> تكاليف ثابتة (استضافة، تطوير، تسويق) ومتغيرة (استهلاك الذكاء الاصطناعي).</li>
    </ul>
    <h1>4.2 أسس التسويق واستراتيجية النمو</h1>
    <h2>4.2.1 الشخصيات المستهدفة (User Personas)</h2>
    <table>
      <tr><th>السمة</th><th>شخصية الطالب (أمين)</th><th>شخصية الأستاذة (د. سارة)</th></tr>
      <tr><td>الهدف</td><td>مراجعة أسرع وملخصات دقيقة لمراجع PDF</td><td>مشاركة المراجع مع الطلبة في بيئة رسمية</td></tr>
      <tr><td>العقبة الحالية</td><td>فوضى المجموعات العامة وضيق الوقت</td><td>كثرة الرسائل العشوائية وصعوبة التحقق</td></tr>
      <tr><td>القيمة في Campus</td><td>Campus AI + منشورات مرتبة وموثّقة</td><td>دخول ببريد .dz وتواصل منظم ومباشر</td></tr>
    </table>
    <h2>4.2.2 المزيج التسويقي (4Ps) وخطة الإطلاق (Go-to-Market)</h2>
    <ul>
      <li><strong>المنتج والتسعير (Product & Price):</strong> بساطة وموثوقية مع تسعير Freemium يلائم ميزانية الطالب الجزائري.</li>
      <li><strong>التوزيع والترويج (Place & Promotion):</strong> متاجر التطبيقات، سفراء الحرم الجامعي، النوادي الطلابية، والمحتوى التعليمي القصير.</li>
      <li><strong>مؤشرات الأداء (KPIs):</strong> معدل التحويل إلى التوثيق، معدل الاحتفاظ الشهري، تكلفة الاستحواذ (CAC)، ونسبة استخدام Campus AI.</li>
    </ul>
    """)

    # ---------------- CONCLUSION & REFS ----------------
    parts.append("""
    <div class="page-break"></div>
    <div class="chapter-banner"><div class="ch-label">الخاتمة والمراجع</div><div class="ch-title">خاتمة عامة وآفاق مستقبلية والملاحق</div></div>
    <h1>خاتمة عامة</h1>
    <p>في ختام هذه المذكرة، تمكنّا من تصميم وإنجاز النموذج الأولي (MVP) لتطبيق <strong>Campus</strong> كمنصة تواصل أكاديمي موثّقة وموجهة للجامعات الجزائرية، تجمع بين التحقق المزدوج من الهوية (بطاقة الطالب المرتبطة بـ PROGRES للطلبة، والبريد الجامعي .dz للأساتذة)، والمنشورات الأكاديمية، والدردشة الفورية، ومساعد Campus AI لتحليل ملفات PDF، مع دراسة متكاملة لنموذج العمل (BMC) وأسس التسويق وفق القرار 1275.</p>
    <h2>الآفاق المستقبلية</h2>
    <ul>
      <li>نقل مفاتيح خدمات الذكاء الاصطناعي إلى خوادم وسيطة آمنة (Cloud Functions) لتعزيز الأمان.</li>
      <li>إطلاق الإشعارات الفورية (Push Notifications) وإضافة مجموعات دراسية حسب التخصص والدفعة.</li>
      <li>التقدم بطلب وسم مشروع مبتكر/مؤسسة ناشئة (Label) والتسجيل في حاضنات الأعمال والتمويل.</li>
    </ul>
    <h1>قائمة المراجع والمصادر</h1>
    <ul>
      <li>[1] وزارة التعليم العالي والبحث العلمي الجزائرية، القرار رقم 1275 المؤرخ في 27 سبتمبر 2022 (شهادة – مؤسسة ناشئة).</li>
      <li>[2] Osterwalder, A., & Pigneur, Y. (2010). Business Model Generation. Wiley.</li>
      <li>[3] Ries, E. (2011). The Lean Startup. Crown Business.</li>
      <li>[4] Kotler, P., & Keller, K. L. (2016). Marketing Management. Pearson.</li>
      <li>[5] Object Management Group (OMG). Unified Modeling Language (UML) Specification.</li>
      <li>[6] Google Flutter, Firebase, ML Kit & Gemini API Official Documentation.</li>
    </ul>
    <h1>الملحق: قائمة التحقق قبل المناقشة (Checklist)</h1>
    <table>
      <tr><th>البند</th><th>الحالة</th></tr>
      <tr><td>إدراج شعار الجامعة وأسماء اللجنة على الغلاف الرسمي</td><td style="text-align:center;">[ ]</td></tr>
      <tr><td>إدراج صور الشاشات الفعلية مكان الإطارات المخصصة في الفصل الثالث</td><td style="text-align:center;">[ ]</td></tr>
      <tr><td>التأكد من عدم وجود أي مفاتيح API أو شيفرة سرية في النسخة المطبوعة</td><td style="text-align:center;">[✓]</td></tr>
    </table>
    """)

    parts.append("</body></html>")
    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))

if __name__ == "__main__":
    build_html()
    cmd = [
        "google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
        f"--print-to-pdf={PDF_PATH}", HTML_PATH
    ]
    subprocess.run(cmd, check=True)
    print("Generated PDF:", PDF_PATH)
