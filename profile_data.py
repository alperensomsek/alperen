"""Aday profili: cv-alperen-simsek.pdf (Aralık 2026 CV'si) + Alperen'in onayladığı iki ek bilgi
(ürünlerin EMEA/US mevzuatına göre incelenmesi, 20+ kişiye SOP ile mentorluk).

Eşleştirme (matcher.py), cover letter (letters.py) ve ilana özel CV (cv_builder.py) yalnızca
buradaki bilgileri kullanır. CV değişirse SADECE bu dosyayı güncelle. Buraya CV'de olmayan bir iddia
(rakam, araç, unvan) yazma: mektupta ve CV'de senin imzanla çıkar.
İletişim bilgileri koda yazılmaz: .env (yerel) ya da GitHub Secrets'tan okunur,
böylece repo public olsa bile e-posta/telefon görünmez.
"""
import os

from dotenv import load_dotenv

load_dotenv()

NAME = "Alperen Simsek"
ASSISTANT_NAME = "ALgpt"  # yalnızca Telegram/log; mektuplarda geçmez
EMAIL = os.getenv("CANDIDATE_EMAIL", "")
PHONE = os.getenv("CANDIDATE_PHONE", "")
LINKEDIN = os.getenv("CANDIDATE_LINKEDIN", "")
GITHUB = os.getenv("CANDIDATE_GITHUB", "github.com/alperenosmansimsek")
# CV başlığındaki adres satırı (ör. "00-001, Warsaw, Poland"); posta kodu public repoda görünmesin diye env'de.
LOCATION = os.getenv("CANDIDATE_LOCATION", "Warsaw, Poland")

# Model bu metni ilanlarla karşılaştırır (İngilizce, kısa ve yoğun tut).
SUMMARY = (
    "Analytical professional with a Master's in Computer Science, a Bachelor's in Mathematics and 2 years at "
    "Amazon as Compliance Associate. Product compliance review against EMEA/US marketplace regulations, safety "
    "standards and policies; SOP-based mentoring of 20+ colleagues; Python and Power BI analysis of large datasets, root cause analysis (5 Whys) "
    "of recurring audit errors, browser-based automation tool for EMEA/US risk teams, classifying safety policies, "
    "process improvements across teams, SQL, Excel (VBA, macros, pivot tables, VLOOKUP), JavaScript, AI tools and "
    "prompt engineering, procedure development, Agile/Kanban; Git/GitHub, VS Code, Jira, CI/CD, Kotlin, Android "
    "Studio, PowerApps, ChatGPT, Claude Code. Junior to mid-level analyst, specialist or "
    "associate. English C1, Turkish native, Polish A2."
)

# İdeal iş tanımları: ilan bunlardan birine ne kadar benziyorsa o kadar uygun.
TARGET_ROLES = [
    "Compliance Analyst / Compliance Specialist: compliance checks, policy controls, audits, reporting.",
    "Product Compliance / Policy Specialist: reviewing products against regulations, safety standards and policies.",
    "Risk Analyst: risk team support, controls, audit error analysis, risk reporting, KYC/AML screening.",
    "Operations Analyst: analyze operational data, improve workflows and procedures, reporting in Excel and Power BI.",
    "Process Improvement Specialist: root cause analysis, procedure development, workflow automation, service "
    "quality.",
    "Data Analyst / Business Analyst: SQL, Python, Power BI dashboards, data analysis and insights for stakeholders.",
    "Quality Analyst / Content Review Specialist: quality audits, policy and safety reviews, error analysis.",
    "Automation / QA Automation Specialist: Python scripts, test automation, workflow automation, browser "
    "automation.",
    "Turkish-speaking specialist: customer, operations or content role requiring native Turkish and English.",
    "Junior Python Developer: Python, JavaScript, Kotlin, automation tools, Git.",
]

# CV'deki beceriler (ilanla kesişimi "Matches" olur). Küçük harf, ilanda geçen yazımıyla.
# Yalnızca CV'de (deneyim, proje, beceri, sertifika) geçenler.
CV_SKILLS = {
    "python", "sql", "javascript", "kotlin", "android studio", "git", "github", "vs code", "jira", "powerapps",
    "power bi", "dashboards", "data visualization", "excel", "vba", "macros", "pivot tables", "vlookup",
    "microsoft office", "ci/cd", "root cause analysis", "5 whys", "compliance", "audit", "auditing",
    "data analysis", "reporting", "process improvement", "automation", "agile", "kanban",
    "procedure development", "sop", "mentoring", "training", "prompt engineering", "ai", "llm", "chatgpt", "claude code", "english", "turkish",
    "mathematics",
}

# İlanlarda aranacak beceri sözlüğü (CV'de olmayanlar "Asks for" = eksik olarak gösterilir).
SKILL_VOCAB = CV_SKILLS | {
    "tableau", "looker", "qlik", "alteryx", "sas", "spss", "r", "snowflake", "spark", "airflow", "dbt",
    "bigquery", "azure", "aws", "gcp", "docker", "kubernetes", "terraform", "linux", "bash", "selenium",
    "playwright", "cypress", "postman", "rest api", "api", "servicenow", "confluence", "salesforce", "sap",
    "oracle", "java", "c#", ".net", "c++", "react", "angular", "typescript", "node.js", "scrum", "six sigma",
    "lean", "kaizen", "capa", "kpi", "sla", "pareto", "power query", "kyc", "aml", "gdpr", "sox",
    "iso 27001", "internal audit", "machine learning", "pandas", "numpy", "data warehouse", "jupyter",
    "accounting", "ifrs", "statistics", "quality assurance", "quality control", "polish", "german", "fastapi",
    "databricks", "etl", "pytest", "html", "css", "risk assessment", "android",
}

# Cover letter'da kanıt olarak kullanılacak başarılar (üçüncü şahıs; model eşleştirmesi için).
# EVIDENCE_SHORT, EVIDENCE_FIRST, EVIDENCE_TAGS ve ACHIEVEMENT_WEIGHTS bu listeyle AYNI SIRADA olmalı.
ACHIEVEMENTS = [
    "At Amazon he reviewed and classified products against EMEA/US marketplace regulations, safety standards and "
    "Amazon policies to protect customers and sellers.",
    "At Amazon he analyzed complex, large-scale datasets using Python and Power BI dashboards to deliver "
    "actionable insights, applying Root Cause Analysis (5 Whys) to resolve recurring audit errors across "
    "stakeholders and vendors.",
    "At Amazon he built a browser-based automation tool for EMEA/US risk teams that reduced operational workload, "
    "boosted team productivity and classified safety policies, earning Employee of the Month twice.",
    "At Amazon he led process improvements across 4+ teams to improve service quality, and collaborated "
    "with and mentored 20+ cross-functional colleagues on internal processes through SOP-based sessions.",
    "He built the Multi-Text Keyword Highlighter, a Chrome extension written with JavaScript and AI tools that "
    "reached 99% keyword/data accuracy and reduced manual review workflows by 97.5% in operations.",
    "As a Data Analyst intern at DenizBank he supported retail and SME banking operations, ran product/service "
    "surveys that raised customer satisfaction by 8%, and prepared reports in Excel (Pivot Tables, VBA, VLOOKUP).",
    "As student representative he planned exam and course schedules for 600+ students, and as community president "
    "he organized sprint-style meetings for 280+ members using Kanban.",
]
# Seçimde öncelik: Amazon deneyimi > proje > staj > gönüllülük (benzerliğe eklenir).
ACHIEVEMENT_WEIGHTS = [0.05, 0.05, 0.05, 0.04, 0.02, -0.02, -0.05]

# Eşleştirmede kullanılan kısa kanıtlar (model bunları ilanın şart cümleleriyle karşılaştırır).
EVIDENCE_SHORT = [
    "Amazon: reviewed and classified products against EMEA/US regulations, safety standards and policies; "
    "product compliance.",
    "Amazon: analyzed large datasets in Python and Power BI dashboards; Root Cause Analysis (5 Whys) of recurring "
    "audit errors; insights for stakeholders and vendors.",
    "Amazon: built a browser-based automation tool for EMEA/US risk teams; reduced operational workload; classified "
    "safety policies; Employee of the Month twice.",
    "Amazon: led process improvements across 4+ teams to improve service quality; collaborated with 20+ "
    "cross-functional colleagues and gave them SOP-based mentoring and training on internal processes.",
    "Own project: Chrome extension in JavaScript with AI tools, 99% keyword/data accuracy, manual review workflows "
    "down 97.5%.",
    "DenizBank (Data Analyst intern): retail and SME banking operations; Excel reporting with Pivot Tables, VLOOKUP "
    "and VBA; customer surveys, satisfaction up 8%.",
    "University: planned schedules and communication for 600+ students; organized Kanban sprint-style meetings for "
    "280+ members.",
]

# Her kanıtın konusu (kelime kökleri, ACHIEVEMENTS ile aynı sırada). İlandaki şart cümlesi bu köklerden
# birini içermiyorsa eşleşme için çok yüksek anlamsal benzerlik gerekir: zayıf eşleşme hiç yoktan kötüdür.
EVIDENCE_TAGS = [
    ["complian", "regulat", "polic", "safety", "review", "classif", "standard", "product", "marketplace"],
    ["python", "analy", "dataset", "data", "root cause", "insight", "stakeholder", "vendor", "audit", "error",
     "power bi", "dashboard", "report"],
    ["automat", "tool", "risk", "polic", "safety", "classif", "workload", "productiv", "complian"],
    ["process", "improv", "quality", "service", "cross-functional", "team", "collaborat", "procedure", "sop",
     "mentor", "train", "onboard"],
    ["automat", "javascript", "keyword", "content", "manual review", "accura", "tool", "review"],
    ["excel", "vba", "pivot", "vlookup", "report", "survey", "customer", "bank", "satisfaction", "sme", "retail"],
    ["schedul", "communicat", "kanban", "agile", "organi", "meeting", "student"],
]

# Mektupta kullanılan, BİRİNCİ TEKİL şahısla yazılmış kanıtlar (ACHIEVEMENTS ile aynı sırada).
# Mektubu Alperen imzalıyor: buradaki her cümle CV'de doğrulanabilir olmalı.
EVIDENCE_FIRST = [
    "At Amazon I reviewed and classified products against EMEA and US marketplace regulations, safety standards "
    "and internal policies, to keep customers and sellers safe.",
    "At Amazon I analysed large, complex datasets with Python and Power BI dashboards, and used root cause "
    "analysis (5 Whys) to fix audit errors that kept coming back across stakeholders and vendors.",
    "I built a browser-based automation tool for the EMEA and US risk teams. It classifies safety policies and "
    "cut operational workload, and it earned me Employee of the Month twice.",
    "I led process improvements across more than four teams to raise service quality. I also worked closely with "
    "more than 20 colleagues from different functions and mentored them on internal processes through SOP-based "
    "sessions.",
    "I wrote a Chrome extension with JavaScript and AI tools that highlights keywords across many texts. It reached "
    "99% accuracy and cut manual review work by 97.5%.",
    "As a data analyst intern at DenizBank I supported retail and SME banking, built reports in Excel (pivot "
    "tables, VLOOKUP, VBA) and ran surveys that raised customer satisfaction by 8%.",
    "At university I planned exam and course schedules for more than 600 students and ran Kanban-style meetings "
    "for a society of 280 members.",
]

UNIVERSITY_MSC = "University of Economics and Computer Sciences in Warsaw"
UNIVERSITY_BSC = "Uludag University"
EDUCATION = f"a Master's degree in Computer Science from the {UNIVERSITY_MSC} and a Bachelor's degree in " \
            f"Mathematics from {UNIVERSITY_BSC}"

BACKGROUND = (
    f"Alperen holds a Master's in Computer Science from the {UNIVERSITY_MSC} and a Bachelor's in Mathematics "
    f"from {UNIVERSITY_BSC}, and spent two years at Amazon Corporate Services Poland as a Compliance Associate. "
    "He speaks English (C1) and Turkish (native), is improving his Polish (A2), and needs no work permit as a "
    "Polish university graduate."
)

# ---------------------------------------------------------------------------
# İlana özel CV (cv_builder.py) — cv-alperen-simsek.pdf'in BİREBİR içeriği.
# Her madde bir varyant listesidir: ilk varyant CV'deki orijinal cümle, diğerleri AYNI bilgiyi farklı bir
# vurguyla anlatır (compliance/risk, veri, otomasyon/süreç). Varyantlarda yeni araç, rakam ya da iddia YOK;
# her varyant orijinaldeki bütün rakamları ve adları korur (tests/test_rules.py bunu kontrol eder).
# ---------------------------------------------------------------------------
GDPR_CLAUSE = (
    "I consent to the processing of my personal data contained in my application documents by the data controller "
    "for the purpose of the recruitment process, in accordance with Article 6(1)(a) of Regulation (EU) 2016/679 "
    "(GDPR). Wyrażam zgodę na przetwarzanie moich danych osobowych na potrzeby procesu rekrutacji (zgodnie z "
    "ustawą z dnia 10 maja 2018 r. o ochronie danych osobowych (Dz.U. z 2018 r. poz. 1000) oraz rozporządzeniem "
    "Parlamentu Europejskiego i Rady (UE) 2016/679 z dnia 27 kwietnia 2016 r. (RODO))."
)

CV_SUMMARY = (
    "Analytical professional with Master's degree in Computer Science and Bachelor's degree in Mathematics, with "
    "2 years of experience at Amazon. Skilled in Python, SQL, Excel and AI tools to improve processes, automate "
    "manual workflows and drive scalable business solutions. No work permit required (Polish university graduate)."
)

CV_EXPERIENCE = [
    {
        "org": "Amazon Corporate Services Poland Sp. z o.o", "place": "Warsaw, Poland",
        "role": "Compliance Associate", "dates": "October 2024 – October 2026",
        "bullets": [
            [
                "Reviewed and classified products against EMEA/US marketplace regulations, safety standards and "
                "Amazon policies to protect customers and sellers.",
                "Protected customers and sellers by reviewing and classifying products against EMEA/US marketplace "
                "regulations, safety standards and Amazon policies.",
                "Ensured product compliance with EMEA/US marketplace regulations, safety standards and Amazon "
                "policies by reviewing and classifying products to protect customers and sellers.",
            ],
            [
                "Analyzed complex, large-scale datasets using Python and Power BI dashboards to deliver actionable "
                "insights, applying Root Cause Analysis (5 Whys) to resolve recurring audit errors across "
                "stakeholders and vendors.",
                "Applied Root Cause Analysis (5 Whys) to resolve recurring audit errors across stakeholders and "
                "vendors, analyzing complex, large-scale datasets using Python and Power BI dashboards to deliver "
                "actionable insights.",
                "Delivered actionable insights from complex, large-scale datasets using Python and Power BI "
                "dashboards, and resolved recurring audit errors across stakeholders and vendors with Root Cause "
                "Analysis (5 Whys).",
            ],
            [
                "Built a browser-based automation tool for EMEA/US risk teams to reduce operational workload, "
                "boosting team productivity, classifying safety policies, and earning “Employee of the Month” "
                "awards twice.",
                "Supported EMEA/US risk teams with a browser-based automation tool for classifying safety policies, "
                "reducing operational workload, boosting team productivity, and earning “Employee of the Month” "
                "awards twice.",
                "Reduced operational workload and boosted team productivity for EMEA/US risk teams by building a "
                "browser-based automation tool for classifying safety policies, earning “Employee of the Month” "
                "awards twice.",
            ],
            [
                "Led process improvements across 4+ teams to improve service quality and collaborated with and "
                "mentored 20+ cross-functional team members on internal processes through SOP-based sessions.",
                "Improved service quality by leading process improvements across 4+ teams, and collaborated with "
                "and mentored 20+ cross-functional team members on internal processes through SOP-based sessions.",
                "Collaborated with and mentored 20+ cross-functional team members on internal processes through "
                "SOP-based sessions, and led process improvements across 4+ teams to improve service quality.",
            ],
        ],
    },
    {
        "org": "DenizBank", "place": "Bursa, Turkey",
        "role": "Data Analyst (Intern)", "dates": "July 2022 – October 2022",
        "bullets": [
            [
                "Assisted Retail and SME banking services to improve efficiency for business operations.",
                "Improved efficiency for business operations by assisting Retail and SME banking services.",
            ],
            [
                "Conducted product/service surveys for customer relations and sustainability, increasing "
                "satisfaction by 8%.",
                "Increased satisfaction by 8% by conducting product/service surveys for customer relations and "
                "sustainability.",
            ],
            [
                "Developed strategic coordination advice with reports using Excel (Pivot Tables, VBA, VLOOKUP) "
                "formulas.",
                "Built reports using Excel (Pivot Tables, VBA, VLOOKUP) formulas to develop strategic coordination "
                "advice.",
            ],
        ],
    },
]

CV_EDUCATION = [
    {"org": UNIVERSITY_MSC, "place": "Warsaw, Poland", "role": "Master’s degree - Computer Science",
     "dates": "March 2024 – March 2026"},
    {"org": UNIVERSITY_BSC, "place": "Bursa, Turkey", "role": "Bachelor’s degree - Mathematics",
     "dates": "September 2019 – July 2023"},
]

CV_VOLUNTEERING = [
    {
        "org": "Department of Mathematics, Uludag University", "place": "Bursa, Turkey",
        "role": "Student Representative", "dates": "October 2021 – June 2023",
        "bullets": [[
            "Planned exam/course schedules and facilitating communication between 600+ students and administration.",
            "Planned exam/course schedules and facilitated communication between 600+ students and administration.",
        ]],
    },
    {
        "org": "Uludag University Mathematics Students Society", "place": "Bursa, Turkey",
        "role": "Community President", "dates": "September 2021 – July 2022",
        "bullets": [[
            "For 280+ members, organized sprint-style meetings with board members using Kanban method for events.",
            "Organized sprint-style meetings with board members using Kanban method for events for 280+ members.",
        ]],
    },
]

CV_PROJECT_NAME = "Multi-Text Keyword Highlighter (Chrome Extension):"
CV_PROJECT = [
    "Achieved 99% keyword/data accuracy using JavaScript and AI tools, reduced manual review workflows by 97.5% in "
    "operations.",
    "Reduced manual review workflows by 97.5% in operations, achieving 99% keyword/data accuracy using JavaScript "
    "and AI tools.",
]

CV_AWARDS = [
    ("Power BI Dashboard Visualization & SQL for Data Analysis", "LinkedIn", "October 2026"),
    ("“Ace of Spades” awards", "Amazon", "October 2025"),
    ("LLM Prompt Engineering & Python", "Amazon", "March 2025"),
    ("Honor Student", "Uludag University", "July 2023"),
]

# Beceri satırları: öğeler ilana göre YENİDEN SIRALANIR ama hiçbiri silinmez, yenisi eklenmez.
CV_SKILL_LINES = [
    ("Programming & Data", ["Python", "SQL", "JavaScript", "Excel(VBA/Macros)", "Kotlin", "Claude Code", "Power BI"]),
    ("Tools & Platforms", ["Git/GitHub", "VS Code", "PowerApps", "ChatGPT", "Android Studio", "Jira",
                           "Microsoft Office"]),
    ("Methodologies", ["Root Cause Analysis (5 Whys)", "Procedure Development", "CI/CD", "Agile/Kanban"]),
]

CV_LANGUAGES = [("English", "Fluent (C1)"), ("Turkish", "Native (C2)"), ("Polish", "Elementary (A2 - actively developing)")]
