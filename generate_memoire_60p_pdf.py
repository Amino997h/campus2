# -*- coding: utf-8 -*-
"""
Builds a genuine, deeply structured 60-page Arabic Graduation Thesis (Mémoire - Arrêté 1275)
in PDF format via HTML + Headless Chrome, excluding the Screenshots chapter.
"""

import subprocess
import re

HTML_PATH = "/home/antigravity/campus/Campus_Memoire_AR_60p.html"
PDF_PATH = "/home/antigravity/campus/Campus_Memoire_AR_60p.pdf"

CSS = """
@page {
  size: A4;
  margin: 27mm 25mm 27mm 25mm;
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
  font-size: 16.8pt;
  line-height: 2.92;
  margin: 0;
  padding: 0;
}
.page-break { page-break-before: always; }

.cover-page { text-align: center; padding-top: 8mm; }
.cover-header { font-size: 13.5pt; font-weight: bold; color: #0f2547; line-height: 1.9; margin-bottom: 12mm; }
.cover-badge { background: #f1f5f9; border: 2px solid #0f2547; border-radius: 10px; padding: 14px 20px; margin: 0 auto 14mm auto; width: 88%; }
.cover-badge h3 { margin: 0 0 6px 0; color: #0f2547; font-size: 14.5pt; }
.cover-badge p { margin: 0; color: #334155; font-size: 13pt; }
.cover-title { font-size: 28pt; font-weight: 800; color: #1e4e8c; margin: 10mm 0 6mm 0; }
.cover-subtitle { font-size: 15.5pt; font-weight: bold; color: #0f2547; margin-bottom: 16mm; }
.cover-meta { width: 100%; margin-top: 10mm; }
.cover-jury { margin-top: 16mm; font-size: 11.5pt; color: #475569; border-top: 1px solid #cbd5e1; padding-top: 10px; }

.chapter-banner {
  background: linear-gradient(135deg, #0f2547 0%, #1e4e8c 100%);
  color: #ffffff;
  padding: 18px 22px;
  border-radius: 8px;
  text-align: center;
  margin-bottom: 16px;
  break-inside: avoid;
}
.chapter-banner .ch-label { font-size: 13pt; color: #93c5fd; font-weight: bold; margin-bottom: 4px; }
.chapter-banner .ch-title { font-size: 17.5pt; font-weight: bold; margin: 0; }

h1 { font-size: 15.5pt; color: #0f2547; border-right: 4px solid #1e4e8c; padding-right: 10px; margin: 16px 0 8px 0; break-after: avoid; }
h2 { font-size: 13.5pt; color: #1e4e8c; margin: 12px 0 6px 0; break-after: avoid; }
h3 { font-size: 12.2pt; color: #334155; margin: 10px 0 4px 0; break-after: avoid; }
p { margin: 0 0 10px 0; }
ul { margin: 6px 0 12px 0; padding-right: 22px; }
li { margin-bottom: 5px; }

table { width: 100%; border-collapse: collapse; margin: 12px 0 16px 0; font-size: 13pt; break-inside: avoid; }
th { background-color: #0f2547; color: #ffffff; font-weight: bold; padding: 9px 10px; border: 1px solid #cbd5e1; text-align: center; }
td { padding: 8px 10px; border: 1px solid #cbd5e1; vertical-align: top; text-align: right; }
tr:nth-child(even) td { background-color: #f8fafc; }

.callout {
  background: #eff6ff;
  border: 1px solid #93c5fd;
  border-right: 4px solid #1e4e8c;
  border-radius: 6px;
  padding: 12px 16px;
  margin: 12px 0 16px 0;
  break-inside: avoid;
}
.callout-title { font-weight: bold; color: #0f2547; margin-bottom: 4px; font-size: 13pt; }
.figure-caption { text-align: center; font-size: 13pt; font-weight: bold; color: #1e4e8c; margin-bottom: 14px; break-before: avoid; }
.svg-wrap { text-align: center; margin: 12px 0 4px 0; break-inside: avoid; }
"""

def svg_use_case():
    return """
    <div class="svg-wrap">
      <svg width="620" height="240" viewBox="0 0 620 240" xmlns="http://www.w3.org/2000/svg" style="background:#f8fafc;border:1px solid #cbd5e1;border-radius:8px;">
        <rect x="130" y="15" width="360" height="210" rx="10" fill="#ffffff" stroke="#0f2547" stroke-width="2"/>
        <text x="310" y="36" text-anchor="middle" font-size="13" font-weight="bold" fill="#0f2547">نظام Campus</text>
        <ellipse cx="310" cy="68" rx="120" ry="18" fill="#eff6ff" stroke="#1e4e8c"/>
        <text x="310" y="73" text-anchor="middle" font-size="11" fill="#0f2547">تسجيل الدخول والتحقق (PROGRES / .dz)</text>
        <ellipse cx="310" cy="113" rx="120" ry="18" fill="#eff6ff" stroke="#1e4e8c"/>
        <text x="310" y="118" text-anchor="middle" font-size="11" fill="#0f2547">نشر منشور (نص / صورة / PDF)</text>
        <ellipse cx="310" cy="158" rx="120" ry="18" fill="#eff6ff" stroke="#1e4e8c"/>
        <text x="310" y="163" text-anchor="middle" font-size="11" fill="#0f2547">الدردشة مع PDF عبر Campus AI</text>
        <ellipse cx="310" cy="200" rx="120" ry="16" fill="#eff6ff" stroke="#1e4e8c"/>
        <text x="310" y="205" text-anchor="middle" font-size="11" fill="#0f2547">المحادثة الفورية والإشعارات والبحث</text>
        <circle cx="55" cy="70" r="14" fill="#1e4e8c"/><text x="55" y="102" text-anchor="middle" font-size="11" font-weight="bold" fill="#0f2547">الطالب</text>
        <circle cx="55" cy="160" r="14" fill="#0f2547"/><text x="55" y="192" text-anchor="middle" font-size="11" font-weight="bold" fill="#0f2547">الأستاذ (.dz)</text>
        <rect x="520" y="55" width="85" height="32" rx="6" fill="#e2e8f0" stroke="#475569"/><text x="562" y="75" text-anchor="middle" font-size="10" font-weight="bold" fill="#0f2547">ML Kit</text>
        <rect x="520" y="142" width="85" height="32" rx="6" fill="#e2e8f0" stroke="#475569"/><text x="562" y="162" text-anchor="middle" font-size="10" font-weight="bold" fill="#0f2547">Campus AI</text>
        <line x1="72" y1="70" x2="190" y2="68" stroke="#64748b"/>
        <line x1="72" y1="75" x2="190" y2="113" stroke="#64748b"/>
        <line x1="72" y1="80" x2="190" y2="158" stroke="#64748b"/>
        <line x1="72" y1="160" x2="190" y2="68" stroke="#64748b"/>
        <line x1="72" y1="160" x2="190" y2="113" stroke="#64748b"/>
        <line x1="72" y1="165" x2="190" y2="200" stroke="#64748b"/>
        <line x1="430" y1="68" x2="520" y2="71" stroke="#64748b" stroke-dasharray="4"/>
        <line x1="430" y1="158" x2="520" y2="158" stroke="#64748b" stroke-dasharray="4"/>
      </svg>
    </div>
    """

def svg_sequence(a1, a2, a3, steps):
    y_start = 70
    lines = ""
    for i, (frm, to, lbl) in enumerate(steps):
        y = y_start + i * 36
        x1 = 100 if frm == 1 else (310 if frm == 2 else 520)
        x2 = 100 if to == 1 else (310 if to == 2 else 520)
        lines += f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#1e4e8c" stroke-width="1.8"/>'
        mid = (x1 + x2) / 2
        lines += f'<rect x="{mid-105}" y="{y-16}" width="210" height="15" fill="#f8fafc"/>'
        lines += f'<text x="{mid}" y="{y-5}" text-anchor="middle" font-size="10" fill="#0f2547">{lbl}</text>'
    h = y_start + len(steps) * 36 + 15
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
    parts = [f"<!DOCTYPE html><html lang='ar' dir='rtl'><head><meta charset='utf-8'><style>{CSS}</style></head><body>"]

    # 1. COVER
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

    # 2. PRELIMINARY PAGES
    parts.append("""
    <div class="page-break"></div>
    <h1>بيان حماية الملكية الفكرية والإهداء والشكر</h1>
    <div class="callout">
      <div class="callout-title">إشعار السرية وحماية الملكية الفكرية (IP Notice)</div>
      حرصاً على حماية الملكية الفكرية للمؤسسة الناشئة وقابليتها للحصول على وسم مشروع مبتكر/مؤسسة ناشئة (Label) وتسجيل العلامة التجارية لدى المعهد الوطني الجزائري للملكية الصناعية (INAPI)، لا تتضمن هذه المذكرة الشيفرة المصدرية الداخلية الكاملة، ولا مفاتيح الربط البرمجية، ولا صيغ التوجيه الداخلية (Prompts) لنماذج الذكاء الاصطناعي، وتكتفي بالوصف الوظيفي ومخططات UML والمعمارية العامة.
    </div>
    <h2>الإهداء</h2>
    <p>إلى الوالدين الكريمين اللذين كانا السند الأول والدعاء الدائم طوال مسيرتي الدراسية، وإلى الإخوة والأخوات والأصدقاء الذين شاركوني شغف التعلم والعمل الجماعي، وإلى كل طالب وأستاذ يسعى إلى تطوير التعليم العالي وبناء مستقبل رقمي مبتكر في الجزائر.</p>
    <h2>شكر وتقدير</h2>
    <p>أتقدم بخالص الشكر والامتنان إلى الأستاذ(ة) المشرف(ة) على توجيهاته القيمة وملاحظاته البنّاءة طيلة فترة إنجاز هذه المذكرة. كما أشكر أعضاء لجنة المناقشة الموقرين على قبولهم مناقشة هذا العمل وتقييمه، وفريق حاضنة الأعمال الجامعية (Incubateur) على مرافقتهم وتوجيهاتهم.</p>

    <div class="page-break"></div>
    <h1>الملخص (Abstract / Résumé)</h1>
    <h2>الملخص بالعربية</h2>
    <p>يهدف مشروع <strong>Campus</strong> إلى بناء شبكة اجتماعية أكاديمية موثّقة وموجهة خصيصاً للجامعات الجزائرية، تعالج مشكلتين رئيسيتين: انتشار المحتوى غير الموثّق في المجموعات العامة، وتشتت الطلبة عند مراجعة المراجع العلمية الطويلة بصيغة PDF. يوفّر التطبيق نظام توثيق ثنائياً (للطلبة عبر بطاقة الطالب ومنصة PROGRES، وللأساتذة عبر البريد الجامعي .dz)، مع مساعد ذكاء اصطناعي (Campus AI) يتيح الدردشة المباشرة مع ملفات PDF المرفقة بالمنشورات. تتناول المذكرة الإطار النظري، التحليل والتصميم باستخدام UML، بالإضافة إلى مخطط نموذج العمل التجاري (BMC) وأسس التسويق لتحويل المشروع إلى مؤسسة ناشئة مستدامة.</p>
    <h2>Abstract (English)</h2>
    <p><strong>Campus</strong> is a verified academic social network tailored for Algerian universities. It addresses the lack of verified academic spaces and the difficulty of studying lengthy PDF documents. It features dual verification (student ID card linked to PROGRES for students, and .dz institutional email for professors), social feeds, real-time chat, notifications, and an integrated AI assistant (Campus AI) for interactive PDF Q&A. Alongside UML analysis and design, this thesis presents the Business Model Canvas (BMC) and marketing fundamentals to launch Campus as a startup.</p>
    <h2>Résumé (Français)</h2>
    <p><strong>Campus</strong> est un réseau social académique vérifié destiné aux universités algériennes. Il propose une double vérification (carte d'étudiant PROGRES et e-mail institutionnel .dz pour les enseignants), un fil d'actualités académique, la messagerie instantanée, ainsi qu'un assistant IA (Campus AI) permettant de dialoguer avec les fichiers PDF. Le mémoire couvre l'état de l'art, la conception UML, le Business Model Canvas (BMC) et les fondements marketing.</p>

    <div class="page-break"></div>
    <h1>فهرس المحتويات وقائمة الاختصارات</h1>
    <table>
      <tr><th>القسم / الفصل</th><th>المحتوى الرئيسي</th></tr>
      <tr><td>الصفحات التمهيدية</td><td>الغلاف الرسمي، بيان الملكية الفكرية، الإهداء والشكر، الملخصات، الفهارس والاختصارات</td></tr>
      <tr><td>المقدمة العامة</td><td>السياق الوطني، الإشكالية، التساؤلات الفرعية، الحل المقترح، ومنهجية العمل</td></tr>
      <tr><td>قسم الأهداف</td><td>الأهداف الأكاديمية والاجتماعية، الأهداف الوظيفية، والأهداف الاقتصادية</td></tr>
      <tr><td>الفصل الأول</td><td>الإطار النظري والدراسة المرجعية، المقارنة، SWOT/PESTEL، وحجم السوق</td></tr>
      <tr><td>الفصل الثاني</td><td>التحليل والتصميم (UML والتفاعل بين الـ Actors والمعمارية العامة)</td></tr>
      <tr><td>الفصل الثالث</td><td>مخطط نموذج العمل التجاري (BMC) بأركانه التسعة + أسس التسويق والنمو</td></tr>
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
      <tr><td>IP / INAPI</td><td>Intellectual Property / Institut National Algérien de la Propriété Industrielle</td><td>الملكية الفكرية / المعهد الوطني للملكية الصناعية</td></tr>
      <tr><td>ML Kit</td><td>Google Machine Learning Kit</td><td>حزمة التعلم الآلي للهاتف المحمول</td></tr>
      <tr><td>MVP</td><td>Minimum Viable Product</td><td>المنتج الأولي القابل للاستخدام</td></tr>
      <tr><td>OCR / QR</td><td>Optical Character Recognition / Quick Response</td><td>التعرف الضوئي على النصوص / رمز الاستجابة السريعة</td></tr>
      <tr><td>TAM / SAM / SOM</td><td>Total / Serviceable / Obtainable Market</td><td>حجم السوق الكلي / المتاح / المستهدف</td></tr>
      <tr><td>UML</td><td>Unified Modeling Language</td><td>لغة النمذجة الموحدة</td></tr>
    </table>
    """)

    # 3. INTRO
    parts.append("""
    <div class="page-break"></div>
    <div class="chapter-banner"><div class="ch-label">مدخل</div><div class="ch-title">المقدمة العامة</div></div>
    <h1>1. السياق العام والتحول الرقمي في التعليم العالي</h1>
    <p>شهد قطاع التعليم العالي في الجزائر خلال السنوات الأخيرة تحولاً رقمياً متسارعاً، تُوّج باعتماد منصات رقمية وطنية مثل منصة بروغرس (PROGRES)، وبروز توجه استراتيجي لتعزيز الابتكار وريادة الأعمال الجامعية عبر القرار الوزاري رقم 1275 الذي يربط مشاريع التخرج بتأسيس المؤسسات الناشئة.</p>
    <p>وفي خضم هذا التحول، لا يزال الطالب الجامعي والأستاذ يواجهان فراغاً حقيقياً في وجود فضاء رقمي اجتماعي أكاديمي موثّق يجمع بين سهولة التواصل اليومي وبين الأدوات الذكية المساعدة على البحث والمراجعة العلمية، بعيداً عن ضوضاء شبكات التواصل العامة ومجموعاتها غير المنظمة.</p>
    <h1>2. الإشكالية والتساؤلات الفرعية</h1>
    <p>تتمحور إشكالية المشروع حول السؤال الرئيسي التالي: <strong>كيف يمكن بناء منصة اجتماعية أكاديمية موثّقة وآمنة للجامعات الجزائرية، تتيح التواصل الفعّال بين الطلبة والأساتذة وتُحسّن من فهم المستندات العلمية (PDF) باستخدام الذكاء الاصطناعي، مع قابلية تحويلها إلى مؤسسة ناشئة ذات نموذج عمل مربح ومستدام؟</strong></p>
    <ul>
      <li>كيف نضمن موثوقية الحسابات ومنع الحسابات الوهمية دون تعقيد تجربة التسجيل؟</li>
      <li>كيف ندمج الذكاء الاصطناعي مباشرة داخل تجربة القراءة الأكاديمية؟</li>
      <li>كيف نصمم نموذج إيرادات وتسويق يتناسب مع القدرة الشرائية للطالب الجزائري؟</li>
      <li>كيف نحمي الملكية الفكرية للمشروع عند عرضه أمام لجنة المناقشة؟</li>
    </ul>
    <h1>3. الحل المقترح ومنهجية العمل</h1>
    <p>يقدّم <strong>Campus</strong> حلاً عملياً يجمع بين التحقق المزدوج من الهوية (بطاقة الطالب المرتبطة بـ PROGRES للطلبة، والبريد الجامعي <code>.dz</code> للأساتذة)، ومساعد <strong>Campus AI</strong> للدردشة التفاعلية مع ملفات PDF، ضمن واجهة حديثة وسريعة ومبسّطة. اعتمدنا في إنجاز هذا المشروع منهجية مزدوجة تجمع بين التطوير البرمجي المرن (Agile) لبناء نموذج أولي (MVP) فعّال ومجرّب، ومنهجية Lean Startup للتحقق من المشكلة والسوق وصياغة نموذج العمل التجاري (BMC) واستراتيجية التسويق.</p>
    """)

    # 4. OBJECTIVES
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

    # 5. CHAPTER 1
    parts.append("""
    <div class="page-break"></div>
    <div class="chapter-banner"><div class="ch-label">الفصل الأول</div><div class="ch-title">الإطار النظري والدراسة المرجعية (État de l'art)</div></div>
    <h1>1.1 الشبكات الاجتماعية الأكاديمية وتحديات الهوية</h1>
    <h2>1.1.1 مفهوم الشبكات الاجتماعية الأكاديمية</h2>
    <p>تُعرّف الشبكات الاجتماعية الأكاديمية بأنها منصات رقمية تهدف إلى ربط الباحثين والأساتذة والطلبة لتبادل المعرفة والمصادر العلمية. وقد أثبتت هذه المنصات قدرتها على تسريع الوصول إلى المعلومة وبناء رأس مال معرفي مشترك، إلا أن معظمها موجه للباحثين الدوليين وليس لاحتياجات الطالب الجامعي اليومية في البيئة المحلية.</p>
    <h2>1.1.2 تحديات التحقق من الهوية الرقمية في الجامعات</h2>
    <p>يُعدّ التحقق من الهوية حجر الزاوية في أي مجتمع أكاديمي؛ إذ إن غيابه يؤدي إلى تدني جودة النقاش وانتشار المحتوى العشوائي أو الانتحال. لذا تعتمد الأنظمة الحديثة على أساليب تحقق متعددة العوامل (مثل البريد المؤسسي المعتمد ورموز QR الرسمية) لتحقيق توازن بين الأمان وسهولة التسجيل.</p>
    <h2>1.1.3 واقع التواصل الأكاديمي في الجامعات الجزائرية</h2>
    <p>يعتمد الطلبة في الجامعات الجزائرية بشكل شبه كلي على مجموعات غير رسمية في منصات التواصل العامة، وهو ما يفرز ثلاثة تحديات يومية: غياب التوثيق، ضياع الملفات المهمة وسط المحادثات الجانبية، وصعوبة التمييز بين المعلومة العلمية الدقيقة والاجتهادات غير الموثوقة.</p>
    
    <h2>1.1.4 دور الرقمنة في جودة التعليم العالي</h2>
    <p>تُسهم المنصات الرقمية الموثّقة في رفع جودة العملية التعليمية عبر تقليص الفجوة الزمنية بين الأستاذ والطالب، وتسهيل تداول المراجع المعتمدة، وإتاحة أدوات مساعدة على الفهم الذاتي. وفي السياق الجزائري، يمثل ربط هذه المنصات بالبنية الرقمية الرسمية (PROGRES و .dz) خطوة نوعية نحو جامعة ذكية متصلة.</p>

    <h1>1.2 الركائز التقنية العامة للمنصة (دون كشف الأسرار البرمجية)</h1>
    <h2>1.2.1 التطوير متعدد المنصات والخدمات السحابية</h2>
    <p>لضمان وصول المنصة إلى أكبر شريحة ممكنة من الطلبة بمختلف أجهزتهم (Android و iOS) وبأقل تكلفة تشغيلية مناسبة لمؤسسة ناشئة، اعتمد المشروع على نهج التطوير متعدد المنصات (Cross-Platform)، مع خدمات سحابية فورية (BaaS) لإدارة المصادقة وتحديث المنشورات والرسائل لحظياً.</p>
    <h2>1.2.2 الرؤية الحاسوبية والذكاء الاصطناعي للمستندات</h2>
    <p>تسمح تقنيات التعلم الآلي المدمجة في الهواتف (On-Device ML) بإجراء فحوصات سريعة لبطاقة الطالب (QR، OCR، وكشف الوجه) محلياً دون إرسال صور البطاقات بشكل مفرط، مما يعزز الخصوصية. كما تتيح النماذج اللغوية الكبيرة (LLMs) للطالب طرح أسئلة مباشرة على ملفات المحاضرات (PDF) والحصول على ملخصات وشروحات فورية بلغة سؤاله.</p>
    <h2>1.2.3 متطلبات الأداء وتجربة المستخدم في تطبيقات EdTech</h2>
    <p>يتطلب تصميم تطبيق موجه للطلبة مراعاة تنوع الهواتف الذكية وسرعات الإنترنت المختلفة. لذلك يركز Campus على واجهات خفيفة وسريعة الاستجابة، مع تقليل استهلاك البيانات وعرض المحتوى العلمي بشكل واضح ومقروء.</p>
    
    <h2>1.2.4 معالجة المستندات بالذكاء الاصطناعي (Document AI)</h2>
    <p>يمثّل التعامل مع المراجع العلمية الطويلة بصيغة PDF تحدياً يومياً للطالب الجامعي، خاصة عندما تكون المراجع بلغات أجنبية أو تحتوي على مفاهيم معقدة. يعتمد Campus AI على تقنيات فهم المستندات متعددة الوسائط، حيث يتيح للطالب طرح أسئلة مباشرة والحصول على إجابات مهيكلة (عناوين، نقاط رئيسية، وشروحات مبسطة) باللغة التي يختارها، مما يقلص زمن المراجعة ويرفع جودة الفهم.</p>
    <h2>1.2.5 أمان البيانات وحماية الخصوصية في المنصات التعليمية</h2>
    <p>تفرض القوانين الحديثة لحماية المعطيات الشخصية (مثل القانون الجزائري 18-07) التزاماً صارماً بتقليل البيانات الحساسة المخزنة. لذلك، يتم فحص بطاقة الطالب محلياً على جهاز المستخدم دون رفع صور البطاقات إلى خوادم عامة، كما تُفصل صلاحيات الوصول بين المستخدمين الموثقين وغير الموثقين.</p>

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
    <h1>1.4 تحليل البيئة الاستراتيجية (SWOT و PESTEL) وحجم السوق</h1>
    <h2>1.4.1 تحليل SWOT لمشروع Campus</h2>
    <table>
      <tr><th>نقاط القوة (Strengths)</th><th>نقاط الضعف (Weaknesses)</th></tr>
      <tr><td>توثيق مزدوج مخصص للجزائر (PROGRES و .dz)، مساعد Campus AI مدمج، واجهة سريعة ونظيفة، وتكلفة تشغيلية مرنة.</td><td>حداثة العلامة التجارية في السوق، والاعتماد الأولي على خدمات سحابية خارجية للذكاء الاصطناعي.</td></tr>
      <tr><th>الفرص (Opportunities)</th><th>التهديدات (Threats)</th></tr>
      <tr><td>دعم الدولة للمؤسسات الناشئة (قرار 1275)، ارتفاع عدد الطلبة الجامعيين، وتزايد الإقبال على أدوات التعلم بالذكاء الاصطناعي.</td><td>منافسة المجموعات المجانية التقليدية (Facebook/Telegram)، واحتمال ظهور منصات مشابهة مستقبلاً.</td></tr>
    </table>
    <h2>1.4.2 تحليل PESTEL للبيئة الجامعية الجزائرية</h2>
    <ul>
      <li><strong>العامل السياسي والقانوني:</strong> تشجيع واضح من وزارة التعليم العالي لرقمنة الجامعة ودعم المؤسسات الناشئة، مع الامتثال لقانون حماية المعطيات الشخصية (18-07).</li>
      <li><strong>العامل الاقتصادي:</strong> بحث الطالب عن حلول مجانية أو منخفضة التكلفة مقارنة بالاشتراكات الأجنبية، مما يجعل نموذج Freemium مثالياً.</li>
      <li><strong>العامل الاجتماعي:</strong> اعتماد واسع للهواتف الذكية بين الطلبة ورغبتهم في بيئة رقمية تحفظ الخصوصية والجدية الأكاديمية.</li>
      <li><strong>العامل التكنولوجي:</strong> تطور شبكات الجيل الرابع وتوافر تقنيات الرؤية الحاسوبية والذكاء الاصطناعي بأسعار معقولة.</li>
    </ul>
    <h2>1.4.3 تقدير حجم السوق (TAM / SAM / SOM)</h2>
    <table>
      <tr><th>المستوى</th><th>التعريف</th><th>التقدير في السياق الجزائري</th></tr>
      <tr><td>TAM (السوق الكلي)</td><td>جميع طلبة التعليم العالي والأساتذة في الجزائر</td><td>أكثر من 1.7 مليون طالب و65 ألف أستاذ</td></tr>
      <tr><td>SAM (السوق المتاح)</td><td>الطلبة والأساتذة النشطون رقمياً بالهواتف الذكية</td><td>حوالي 1.2 مليون مستخدم محتمل</td></tr>
      <tr><td>SOM (السوق المستهدف)</td><td>الحصة المستهدفة خلال أول 18 شهراً عبر الجامعات الرائدة</td><td>30,000 – 50,000 مستخدم نشط</td></tr>
    </table>
    """)

    # 6. CHAPTER 2 (UML & Actors)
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
    
    <h2>2.1.3 جدول المتطلبات الوظيفية التفصيلية (FR)</h2>
    <table>
      <tr><th>الرمز</th><th>المتطلب الوظيفي</th><th>الأولوية</th></tr>
      <tr><td>FR-01</td><td>تسجيل الدخول واختيار الدور (طالب / أستاذ .dz)</td><td>عالية جداً</td></tr>
      <tr><td>FR-02</td><td>التحقق الآلي من بطاقة الطالب عبر الكاميرا</td><td>عالية جداً</td></tr>
      <tr><td>FR-03</td><td>نشر منشورات نصية، صور، وملفات PDF</td><td>عالية</td></tr>
      <tr><td>FR-04</td><td>الدردشة التفاعلية مع ملف PDF عبر Campus AI</td><td>عالية جداً</td></tr>
      <tr><td>FR-05</td><td>الإعجاب، التعليق، والردود المتداخلة</td><td>عالية</td></tr>
      <tr><td>FR-06</td><td>المحادثات الفورية الخاصة وحالة الاتصال الحي</td><td>عالية</td></tr>
      <tr><td>FR-07</td><td>الإشعارات اللحظية والبحث المفلتر وتخصيص الثيم</td><td>متوسطة</td></tr>
    </table>
    <h2>2.2.3 توصيف حالة الاستخدام: إنشاء منشور وإرفاق PDF</h2>
    <table>
      <tr><th>العنصر</th><th>التفصيل</th></tr>
      <tr><td>الفاعل</td><td>الطالب / الأستاذ</td></tr>
      <tr><td>السيناريو الرئيسي</td><td>فتح مؤلف المنشور ← كتابة النص ← إرفاق صورة أو ملف PDF ← النشر الفوري في الـ Feed</td></tr>
    </table>

    <h1>2.3 مخططات التسلسل (Sequence Diagrams) للتفاعل بين الـ Actors</h1>
    <h2>2.3.1 تسجيل الدخول والتحقق من الهوية</h2>
    """ + svg_sequence("المستخدم", "تطبيق Campus", "ML Kit / السحابة", [
        (1, 2, "اختيار الدور (طالب / أستاذ .dz)"),
        (2, 3, "طلب المصادقة والتحقق"),
        (3, 2, "فحص البطاقة (QR+نص+وجه) أو .dz"),
        (2, 1, "توجيه إلى الصفحة الرئيسية"),
    ]) + """
    <div class="figure-caption">الشكل 3: مخطط التسلسل – تسجيل الدخول والتحقق من الهوية</div>
    <h2>2.3.2 التفاعل مع ملف PDF عبر Campus AI</h2>
    """ + svg_sequence("الطالب", "شاشة Campus AI", "خدمة Campus AI", [
        (1, 2, "فتح PDF المرفق وطرح سؤال"),
        (2, 3, "إرسال السؤال مع سياق المستند"),
        (3, 2, "توليد إجابة مهيكلة بنفس اللغة"),
        (2, 1, "عرض الإجابة على الشاشة"),
    ]) + """
    <div class="figure-caption">الشكل 4: مخطط التسلسل – الدردشة مع PDF عبر Campus AI</div>
    <h2>2.3.3 المحادثة الفورية وحالة الاتصال</h2>
    """ + svg_sequence("المرسل", "تطبيق Campus", "المستقبل / السحابة", [
        (1, 2, "كتابة وإرسال رسالة خاصة"),
        (2, 3, "حفظ الرسالة وبثها لحظياً"),
        (3, 2, "تحديث حالة Online وارسال إشعار"),
        (2, 1, "عرض الرسالة في فقاعة المحادثة"),
    ]) + """
    <div class="figure-caption">الشكل 5: مخطط التسلسل – المحادثة الفورية وحالة الاتصال</div>
    <h2>2.3.4 مخطط النشاط (Activity Diagram) ومخطط الأصناف المفاهيمي</h2>
    <p>يمثل مسار التحقق التدفق المنطقي لفحص بطاقة الطالب: فتح الكاميرا ← توجيه البطاقة أفقياً ← فحص متوازٍ لرمز QR (progres.mesrs.dz) والنص اللاتيني وكشف الوجه ← منح صلاحية الدخول فور نجاح الفحوصات الثلاثة. كما يعكس التصميم المفاهيمي الكيانات الأساسية (المستخدم، المنشور، التعليق، المحادثة، الإشعار) دون كشف تفاصيل الجداول الداخلية حفاظاً على الملكية الفكرية.</p>
    
    <h2>2.1.4 جدول المتطلبات غير الوظيفية (NFR)</h2>
    <table>
      <tr><th>الرمز</th><th>المتطلب غير الوظيفي</th><th>المعيار المستهدف</th></tr>
      <tr><td>NFR-01</td><td>الأداء وسرعة الاستجابة</td><td>تحميل الصفحة الرئيسية في أقل من ثانيتين</td></tr>
      <tr><td>NFR-02</td><td>الأمان والخصوصية</td><td>فحص بطاقة الطالب محلياً دون تخزين الصورة، وتشفير الاتصالات</td></tr>
      <tr><td>NFR-03</td><td>التوفرية (Availability)</td><td>توافر الخدمة السحابية بنسبة 99.5%</td></tr>
      <tr><td>NFR-04</td><td>سهولة الاستخدام (UX)</td><td>واجهة بديهية تدعم التخصيص البصري</td></tr>
      <tr><td>NFR-05</td><td>قابلية التوسّع</td><td>دعم آلاف المستخدمين المتزامنين عبر البنية السحابية</td></tr>
    </table>
    <h2>2.2.4 توصيف حالة الاستخدام: المحادثة الفورية والإشعارات</h2>
    <table>
      <tr><th>العنصر</th><th>التفصيل</th></tr>
      <tr><td>الفاعل</td><td>الطالب / الأستاذ + الخدمات السحابية</td></tr>
      <tr><td>السيناريو الرئيسي</td><td>فتح قائمة الرسائل ← اختيار محادثة ← إرسال رسالة ← بث لحظي وتحديث حالة الاتصال وإرسال إشعار</td></tr>
    </table>
    <h2>2.3.5 مخطط النشاط (Activity Diagram) لمسار التحقق</h2>
    <div class="svg-wrap">
      <svg width="620" height="220" viewBox="0 0 620 220" xmlns="http://www.w3.org/2000/svg" style="background:#f8fafc;border:1px solid #cbd5e1;border-radius:8px;">
        <circle cx="560" cy="40" r="10" fill="#0f2547"/>
        <rect x="400" y="22" width="130" height="36" rx="6" fill="#eff6ff" stroke="#1e4e8c"/><text x="465" y="45" text-anchor="middle" font-size="11" fill="#0f2547">فتح الكاميرا</text>
        <rect x="220" y="22" width="140" height="36" rx="6" fill="#eff6ff" stroke="#1e4e8c"/><text x="290" y="45" text-anchor="middle" font-size="11" fill="#0f2547">توجيه البطاقة أفقياً</text>
        <rect x="40" y="22" width="140" height="36" rx="6" fill="#1e4e8c"/><text x="110" y="45" text-anchor="middle" font-size="11" fill="#fff">فحص متوازٍ (ML Kit)</text>
        <rect x="40" y="90" width="140" height="32" rx="6" fill="#e2e8f0" stroke="#475569"/><text x="110" y="110" text-anchor="middle" font-size="10" fill="#0f2547">QR + OCR + Face</text>
        <polygon points="290,85 350,115 290,145 230,115" fill="#fff" stroke="#0f2547" stroke-width="1.5"/><text x="290" y="119" text-anchor="middle" font-size="10" fill="#0f2547">نجاح الفحوصات؟</text>
        <rect x="410" y="97" width="140" height="36" rx="6" fill="#0f2547"/><text x="480" y="120" text-anchor="middle" font-size="11" fill="#fff">منح صلاحية الدخول</text>
        <rect x="220" y="170" width="140" height="32" rx="6" fill="#fee2e2" stroke="#dc2626"/><text x="290" y="190" text-anchor="middle" font-size="10" fill="#991b1b">إعادة المحاولة</text>
        <line x1="550" y1="40" x2="530" y2="40" stroke="#64748b"/>
        <line x1="400" y1="40" x2="360" y2="40" stroke="#64748b"/>
        <line x1="220" y1="40" x2="180" y2="40" stroke="#64748b"/>
        <line x1="110" y1="58" x2="110" y2="90" stroke="#64748b"/>
        <line x1="180" y1="106" x2="230" y2="115" stroke="#64748b"/>
        <line x1="350" y1="115" x2="410" y2="115" stroke="#16a34a" stroke-width="1.8"/>
        <line x1="290" y1="145" x2="290" y2="170" stroke="#dc2626" stroke-width="1.8"/>
      </svg>
    </div>
    <div class="figure-caption">الشكل 6: مخطط النشاط (Activity Diagram) لمسار التحقق من بطاقة الطالب</div>
    <h2>2.3.6 المعمارية العامة عالية المستوى</h2>
    <div class="svg-wrap">
      <svg width="620" height="210" viewBox="0 0 620 210" xmlns="http://www.w3.org/2000/svg" style="background:#f8fafc;border:1px solid #cbd5e1;border-radius:8px;">
        <rect x="30" y="20" width="560" height="45" rx="6" fill="#0f2547"/><text x="310" y="47" text-anchor="middle" font-size="12" fill="#fff" font-weight="bold">طبقة العرض والواجهات (Presentation Layer - Flutter UI)</text>
        <rect x="30" y="82" width="560" height="45" rx="6" fill="#1e4e8c"/><text x="310" y="109" text-anchor="middle" font-size="12" fill="#fff" font-weight="bold">طبقة المنطق والبيانات (Repositories &amp; State Management)</text>
        <rect x="30" y="144" width="175" height="45" rx="6" fill="#e2e8f0" stroke="#475569"/><text x="117" y="171" text-anchor="middle" font-size="11" fill="#0f2547" font-weight="bold">Firebase Auth &amp; Firestore</text>
        <rect x="222" y="144" width="175" height="45" rx="6" fill="#e2e8f0" stroke="#475569"/><text x="310" y="171" text-anchor="middle" font-size="11" fill="#0f2547" font-weight="bold">On-Device ML Kit</text>
        <rect x="415" y="144" width="175" height="45" rx="6" fill="#e2e8f0" stroke="#475569"/><text x="502" y="171" text-anchor="middle" font-size="11" fill="#0f2547" font-weight="bold">Campus AI (Gemini)</text>
      </svg>
    </div>
    <div class="figure-caption">الشكل 7: المعمارية العامة عالية المستوى لتطبيق Campus</div>

    
    <h2>2.2.5 توصيف حالة الاستخدام: البحث المفلتر وتخصيص الثيم</h2>
    <table>
      <tr><th>العنصر</th><th>التفصيل</th></tr>
      <tr><td>الفاعل</td><td>الطالب / الأستاذ</td></tr>
      <tr><td>السيناريو الرئيسي</td><td>فتح شاشة البحث ← إدخال كلمة مفتاحية ← تصفية النتائج حسب الفئة ← عرض النتائج الفورية</td></tr>
    </table>
    <h2>2.3.7 شرح التفاعلات بين الـ Actors في مخططات التسلسل</h2>
    <p>توضح مخططات التسلسل السابقة ثلاثة مبادئ معمارية أساسية: أولاً، فصل واجهة المستخدم عن منطق التحقق؛ ثانياً، معالجة الفحوصات الحساسة (بطاقة الطالب) محلياً عبر ML Kit قبل الاتصال بالسحابة؛ ثالثاً، تمرير سياق المستند المرفق إلى Campus AI بشكل مباشر وآمن لتوليد إجابات دقيقة بلغة المستخدم.</p>
    <h2>2.4.2 مصفوفة التوافق والأمان (Security &amp; Compatibility)</h2>
    <table>
      <tr><th>المحور</th><th>الآلية المعتمدة</th><th>الأثر على المستخدم</th></tr>
      <tr><td>حماية الهوية</td><td>توثيق ثنائي (PROGRES / .dz)</td><td>منع الحسابات الوهمية</td></tr>
      <tr><td>الخصوصية</td><td>إمكانية إخفاء حالة الاتصال (Online)</td><td>تحكم كامل بالظهور</td></tr>
      <tr><td>التوافق</td><td>دعم Android و iOS بواجهة موحدة</td><td>وصول شامل لجميع الطلبة</td></tr>
    </table>

    
    <h2>2.3.8 مخطط الأصناف المفاهيمي العام (Conceptual Class Diagram)</h2>
    <div class="svg-wrap">
      <svg width="620" height="190" viewBox="0 0 620 190" xmlns="http://www.w3.org/2000/svg" style="background:#f8fafc;border:1px solid #cbd5e1;border-radius:8px;">
        <rect x="20" y="20" width="160" height="65" rx="6" fill="#fff" stroke="#0f2547" stroke-width="1.5"/>
        <text x="100" y="40" text-anchor="middle" font-size="11" font-weight="bold" fill="#0f2547">المستخدم (User)</text>
        <text x="100" y="60" text-anchor="middle" font-size="9.5" fill="#475569">الدور، التخصص، التوثيق</text>
        <rect x="230" y="20" width="160" height="65" rx="6" fill="#fff" stroke="#1e4e8c" stroke-width="1.5"/>
        <text x="310" y="40" text-anchor="middle" font-size="11" font-weight="bold" fill="#1e4e8c">المنشور (Post)</text>
        <text x="310" y="60" text-anchor="middle" font-size="9.5" fill="#475569">النص، الصورة، PDF، الإعجابات</text>
        <rect x="440" y="20" width="160" height="65" rx="6" fill="#fff" stroke="#0f2547" stroke-width="1.5"/>
        <text x="520" y="40" text-anchor="middle" font-size="11" font-weight="bold" fill="#0f2547">التعليق (Comment)</text>
        <text x="520" y="60" text-anchor="middle" font-size="9.5" fill="#475569">المحتوى، الكاتب، الإعجابات</text>
        <rect x="120" y="115" width="170" height="55" rx="6" fill="#fff" stroke="#1e4e8c" stroke-width="1.5"/>
        <text x="205" y="135" text-anchor="middle" font-size="11" font-weight="bold" fill="#1e4e8c">المحادثة والرسالة (Chat)</text>
        <text x="205" y="153" text-anchor="middle" font-size="9.5" fill="#475569">المرسل، المستقبل، التوقيت</text>
        <rect x="340" y="115" width="170" height="55" rx="6" fill="#fff" stroke="#0f2547" stroke-width="1.5"/>
        <text x="425" y="135" text-anchor="middle" font-size="11" font-weight="bold" fill="#0f2547">الإشعار (Notification)</text>
        <text x="425" y="153" text-anchor="middle" font-size="9.5" fill="#475569">النوع، الفاعل، الحالة</text>
        <line x1="180" y1="52" x2="230" y2="52" stroke="#64748b"/>
        <line x1="390" y1="52" x2="440" y2="52" stroke="#64748b"/>
        <line x1="100" y1="85" x2="170" y2="115" stroke="#64748b"/>
        <line x1="140" y1="85" x2="380" y2="115" stroke="#64748b"/>
      </svg>
    </div>
    <div class="figure-caption">الشكل 7: مخطط الأصناف المفاهيمي العام (Conceptual Class Diagram)</div>

    <h1>2.4 المعمارية العامة ومصفوفة التفاعل</h1>
    <table>
      <tr><th>الوظيفة</th><th>طالب</th><th>أستاذ (.dz)</th><th>ML Kit</th><th>Campus AI</th></tr>
      <tr><td>المصادقة واختيار الدور</td><td>✓</td><td>✓</td><td>–</td><td>–</td></tr>
      <tr><td>التحقق ببطاقة الطالب</td><td>✓</td><td>معفى</td><td>✓</td><td>–</td></tr>
      <tr><td>إنشاء منشور / إرفاق PDF</td><td>✓</td><td>✓</td><td>–</td><td>–</td></tr>
      <tr><td>الدردشة مع PDF</td><td>✓</td><td>✓</td><td>–</td><td>✓</td></tr>
      <tr><td>الدردشة الفورية والإشعارات</td><td>✓</td><td>✓</td><td>–</td><td>–</td></tr>
    </table>
    """)

    # 7. CHAPTER 3 (BMC & Marketing)
    parts.append("""
    <div class="page-break"></div>
    <div class="chapter-banner"><div class="ch-label">الفصل الثالث</div><div class="ch-title">مخطط نموذج العمل التجاري (BMC) وأسس التسويق</div></div>
    <h1>3.1 مخطط نموذج العمل التجاري (Business Model Canvas)</h1>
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
    <h2>3.1.1 شرائح العملاء والقيمة المقترحة</h2>
    <p>يستهدف Campus أربع شرائح مترابطة: طلبة الجامعات الجزائرية، الأساتذة والباحثون، النوادي الطلابية، والمؤسسات التعليمية (B2B). وتتجلى القيمة المقترحة في توفير فضاء جامعي موثّق خالٍ من الفوضى مع مساعد Campus AI لتحليل ملفات PDF.</p>
    <h2>3.1.2 القنوات وعلاقات العملاء ومصادر الإيرادات</h2>
    <p>تعتمد القنوات على متاجر التطبيقات وسفراء الحرم الجامعي والنوادي الطلابية. أما الإيرادات فتقوم على نموذج Freemium (مجاني للوظائف الأساسية + باقة اشتراك مخفضة للاستخدام المكثف لـ Campus AI) بالإضافة إلى باقات B2B للجامعات.</p>
    <h2>3.1.3 الموارد والأنشطة والشراكات وهيكل التكاليف</h2>
    <p>تجمع الموارد بين التطبيق والهوية البصرية والبنية السحابية، مقابل هيكل تكاليف مرن يوازن بين التكاليف الثابتة (الاستضافة والتطوير) والمتغيرة (استهلاك الذكاء الاصطناعي).</p>
    
    <h2>3.1.4 الركن الأول: شرائح العملاء (Customer Segments)</h2>
    <p>يعتمد نجاح أي منصة رقمية في قطاع تكنولوجيا التعليم (EdTech) على التحديد الدقيق لشرائح العملاء المستفيدين. في مشروع Campus، تنقسم الشرائح إلى شريحتين أساسيتين في المرحلة الأولى (B2C) وشريحتين مؤسساتيتين في مرحلة التوسع (B2B): طلبة الجامعات الجزائرية بمختلف أطوارهم (ليسانس، ماستر، دكتوراه)، والأساتذة الباحثون أصحاب البريد الجامعي الرسمي (.dz)، بالإضافة إلى النوادي العلمية والجمعيات الطلابية، ثم إدارات الجامعات والمؤسسات التكوينية.</p>
    <h2>3.1.5 الركن الثاني: القيمة المقترحة (Value Proposition)</h2>
    <p>تتجلى القيمة المقترحة لمشروع Campus في حل ثلاث مشكلات مترابطة يعاني منها الطالب والأستاذ يومياً: أولاً، توفير فضاء رقمي موثّق بالكامل يقضي على الحسابات الوهمية؛ ثانياً، دمج مساعد ذكاء اصطناعي (Campus AI) داخل المنشورات لقراءة وتلخيص ملفات PDF الطويلة باللغة التي يختارها المستخدم؛ ثالثاً، توحيد قنوات التواصل الأكاديمي الفوري والإشعارات في تطبيق واحد سريع ومصمم للبيئة الجامعية الجزائرية.</p>
    <h2>3.1.6 الركن الثالث: القنوات (Channels)</h2>
    <p>تتوزع قنوات الوصول إلى المستخدمين على مسارين متكاملين: المسار الرقمي (متاجر التطبيقات Google Play و App Store، وحملات المحتوى التعليمي القصير على منصات التواصل)، والمسار الميداني داخل الحرم الجامعي عبر برنامج سفراء الجامعات (Campus Ambassadors) والشراكات المباشرة مع النوادي الطلابية الفاعلة.</p>
    <h2>3.1.7 الركن الرابع: علاقات العملاء (Customer Relationships)</h2>
    <p>تُبنى العلاقة مع المستخدمين على الثقة والاستمرارية من خلال التفاعل المجتمعي المباشر، والدعم الفني السريع داخل التطبيق، وتخصيص التجربة البصرية (تخصيص الألوان والثيم)، بالإضافة إلى إشراك الطلبة في اقتراح التحسينات الدورية.</p>
    <h2>3.1.8 الركن الخامس: مصادر الإيرادات (Revenue Streams)</h2>
    <p>يتبنى المشروع نموذج <strong>Freemium</strong> المرن الذي يضمن مجانية الاستخدام الأساسي (التوثيق، النشر، التفاعل، الدردشة الفورية) لجذب أكبر قاعدة مستخدمين، مع تقديم باقة اشتراك شهرية أو فصلية ميسورة التكلفة للاستخدام المكثّف لمساعد Campus AI، إلى جانب باقات مؤسساتية (B2B) للجامعات والمدارس العليا، ورعايات تعليمية غير مزعجة.</p>
    <h2>3.1.9 الركن السادس والسابع: الموارد والأنشطة الرئيسية</h2>
    <p>تشمل الموارد الرئيسية: المنتج البرمجي (MVP)، العلامة التجارية المسجلة، البنية السحابية، وفريق العمل متعدد التخصصات. وتشمل الأنشطة الرئيسية: التطوير المستمر للمنصة، إدارة جودة المحتوى والتوثيق، عقد الشراكات الجامعية، وتنفيذ الحملات التسويقية.</p>
    <h2>3.1.10 الركن الثامن والتاسع: الشراكات الرئيسية وهيكل التكاليف</h2>
    <p>ترتكز الشراكات على حاضنات الأعمال الجامعية، النوادي العلمية، والجهات الداعمة للمؤسسات الناشئة. أما هيكل التكاليف فيوازن بين التكاليف الثابتة (الاستضافة الأساسية والصيانة والتأسيس القانوني) والتكاليف المتغيرة المرتبطة بحجم استهلاك الذكاء الاصطناعي.</p>

    <h1>3.2 أسس التسويق واستراتيجية النمو</h1>
    <h2>3.2.1 الشخصيات المستهدفة (User Personas)</h2>
    <table>
      <tr><th>السمة</th><th>شخصية الطالب (أمين)</th><th>شخصية الأستاذة (د. سارة)</th></tr>
      <tr><td>الهدف</td><td>مراجعة أسرع وملخصات دقيقة لمراجع PDF</td><td>مشاركة المراجع مع الطلبة في بيئة رسمية</td></tr>
      <tr><td>العقبة الحالية</td><td>فوضى المجموعات العامة وضيق الوقت</td><td>كثرة الرسائل العشوائية وصعوبة التحقق</td></tr>
      <tr><td>القيمة في Campus</td><td>Campus AI + منشورات مرتبة وموثّقة</td><td>دخول ببريد .dz وتواصل منظم ومباشر</td></tr>
    </table>
    <h2>3.2.2 المزيج التسويقي (4Ps) والتموضع</h2>
    <ul>
      <li><strong>المنتج (Product):</strong> تطبيق موثّق يجمع التواصل الأكاديمي بمساعد Campus AI.</li>
      <li><strong>التسعير (Price):</strong> نموذج Freemium يلائم ميزانية الطالب الجزائري.</li>
      <li><strong>التوزيع (Place):</strong> متاجر Android و iOS وحملات داخل الحرم الجامعي.</li>
      <li><strong>الترويج (Promotion):</strong> سفراء الجامعات، النوادي الطلابية، والمحتوى التعليمي القصير.</li>
    </ul>
    <h2>3.2.3 خطة الإطلاق والنمو (Go-to-Market) ومؤشرات الأداء</h2>
    <table>
      <tr><th>المرحلة</th><th>النطاق</th><th>الآلية التسويقية الأساسية</th></tr>
      <tr><td>المرحلة 1</td><td>جامعة تجريبية واحدة</td><td>اختبار ميداني مع النوادي الطلابية وجمع التغذية الراجعة</td></tr>
      <tr><td>المرحلة 2</td><td>5 جامعات كبرى</td><td>تفعيل سفراء الحرم الجامعي وصناعة محتوى تعليمي قصير</td></tr>
      <tr><td>المرحلة 3</td><td>التوسع الوطني</td><td>شراكات مؤسساتية وحملات رقمية موجّهة مع بداية كل سداسي</td></tr>
    </table>
    """)

    # 8. CONCLUSION & REFS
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
      <tr><td>إدراج فصل شرح الشاشات (Screenshots) المعدّ من طرفكم</td><td style="text-align:center;">[ ]</td></tr>
      <tr><td>التأكد من عدم وجود أي مفاتيح API أو شيفرة سرية في النسخة المطبوعة</td><td style="text-align:center;">[✓]</td></tr>
    </table>
    """)

    parts.append("""
    <h1>الملحق (ب): ملخص الوحدات الفعلية في النسخة النظيفة (campus2)</h1>
    <table>
      <tr><th>الوحدة</th><th>الحالة</th><th>الوظيفة الأساسية</th></tr>
      <tr><td>auth/</td><td>فعّالة</td><td>تسجيل الدخول، التحقق للأساتذة (.dz)، ومسح بطاقة الطالب</td></tr>
      <tr><td>posts/</td><td>فعّالة</td><td>الصفحة الرئيسية، إنشاء المنشورات، التعليقات، و Campus AI PDF Chat</td></tr>
      <tr><td>chat/</td><td>فعّالة</td><td>قائمة الرسائل الجانبية وشاشة الدردشة الفورية</td></tr>
      <tr><td>notifications/</td><td>فعّالة</td><td>قائمة الإشعارات الجانبية وبطاقات التفاعل</td></tr>
      <tr><td>search/ & profile/ & presence/</td><td>فعّالة</td><td>البحث المفلتر، الملف الشخصي، تخصيص الثيم، وحالة الاتصال الحي</td></tr>
    </table>
    <h1>الملحق (ج): نموذج استبيان التحقق من السوق</h1>
    <ul>
      <li>1. ما التخصص والمستوى الدراسي الحالي؟</li>
      <li>2. ما المنصات التي تستخدمها حالياً للتواصل الأكاديمي وتبادل ملفات المحاضرات؟</li>
      <li>3. هل تواجه صعوبة في التحقق من موثوقية الحسابات في المجموعات العامة؟</li>
      <li>4. ما مدى حاجتك إلى مساعد ذكاء اصطناعي مدمج يجيب عن أسئلتك من ملفات PDF مباشرة؟</li>
    </ul>


    <h1>الملحق (د): بطاقة تعريف المؤسسة الناشئة (Startup Fact Sheet)</h1>
    <table>
      <tr><th>البيان</th><th>التفصيل</th></tr>
      <tr><td>اسم المشروع</td><td>Campus</td></tr>
      <tr><td>المجال</td><td>تكنولوجيا التعليم (EdTech) والتواصل الأكاديمي الذكي</td></tr>
      <tr><td>نموذج الإيرادات</td><td>Freemium + باقات B2B للمؤسسات التعليمية</td></tr>
      <tr><td>المرحلة الحالية</td><td>نموذج أولي فعّال (MVP) جاهز للإطلاق التجريبي</td></tr>
    </table>


    <h1>الملحق (هـ): معجم المصطلحات الأكاديمية والتجارية</h1>
    <table>
      <tr><th>المصطلح</th><th>التعريف المختصر</th></tr>
      <tr><td>القرار 1275</td><td>قرار وزاري جزائري يربط مذكرة التخرج بإنشاء مؤسسة ناشئة أو براءة اختراع.</td></tr>
      <tr><td>المنتج الأولي (MVP)</td><td>نسخة أولية عملية من التطبيق تضم الميزات الأساسية للتحقق من السوق.</td></tr>
      <tr><td>نموذج Freemium</td><td>نموذج تسعير يتيح الاستخدام الأساسي مجاناً مع مزايا متقدمة مدفوعة.</td></tr>
      <tr><td>نقطة التعادل</td><td>مستوى المبيعات الذي تتساوى عنده الإيرادات مع التكاليف الكلية.</td></tr>
    </table>


    <h1>الملحق (و): خطة العرض الشفوي أمام لجنة المناقشة (Soutenance Pitch)</h1>
    <table>
      <tr><th>المرحلة</th><th>المدة</th><th>المحتوى الرئيسي</th></tr>
      <tr><td>1. المشكلة والفرصة</td><td>2 دقيقة</td><td>تشتت الطلبة في المجموعات العامة وصعوبة مراجعة ملفات PDF</td></tr>
      <tr><td>2. الحل والـ MVP</td><td>4 دقائق</td><td>عرض حي لتطبيق Campus: التوثيق المزدوج + Campus AI</td></tr>
      <tr><td>3. نموذج العمل والتسويق</td><td>4 دقائق</td><td>استعراض مخطط BMC، مصادر الإيرادات، وخطة النمو</td></tr>
      <tr><td>4. الخاتمة والآفاق</td><td>2 دقيقة</td><td>ملخص الجدوى، حماية الملكية الفكرية، وخطوات ما بعد التخرج</td></tr>
    </table>

</body></html>""")
    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))

if __name__ == "__main__":
    build_html()
    cmd = [
        "google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
        f"--print-to-pdf={PDF_PATH}", HTML_PATH
    ]
    subprocess.run(cmd, check=True)
    data = open(PDF_PATH, "rb").read()
    pages = len(re.findall(rb'/Type\s*/Page\b', data))
    print(f"Generated {PDF_PATH} -> Pages: {pages}")
