# Base resume generator.
# Usage: python resume_template_base.py [font_size=10.5] [leading_mult=1.4] [section_space=5]
# Edit CONTACT, COMPANY, SUMMARY, SKILLS and JOBS. Use approved wording only (03_core_skills.md, 04_experience_bullets.md).
import sys
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch

CONTACT = "[CITY_STATE] &nbsp;|&nbsp; [PHONE_NUMBER] &nbsp;|&nbsp; [EMAIL_ADDRESS]"
COMPANY = "COMPANY_NAME"   # underscores for spaces
SUMMARY = ("Write a 4-5 sentence summary tailored to the job, using only confirmed facts.")
SKILLS = [
    ("Support", "Troubleshooting, issue escalation, ticketing systems"),
    ("Tools", "Jira, Confluence wikis, SQL, Excel (VLOOKUP, pivot tables, VBA)"),
]
JOBS = [
    ("Inventory Specialist — Walgreens, Michigan City, IN", "May 2026 – Present", [
        "Manage store inventory and support pharmacy staff with prescription fulfillment.",
        "Receive goods from 10+ vendors weekly, verifying shipments and maintaining accurate inventory records.",
        "Guide customers through product selection and checkout, handling point-of-sale transactions and returns.",
    ]),
    ("Sr. Site Reliability / Software Engineer — Enova, Chicago, IL", "Dec 2018 – Feb 2022", [
        "Provided escalated support and development for a consumer lending platform, acting as liaison between call center agents, internal teams, and developers.",
    ]),
    ("VoIP Support Specialist — Percipia, Chicago, IL", "Oct 2017 – Dec 2018", [
        "Supported 10+ B2B hospitality clients across multiple states by phone, remote session, and on-site.",
    ]),
    ("Sr. Budget Analyst — NIPSCO/NiSource, Merrillville, IN", "Oct 2013 – Dec 2016", [
        "Monitored forecasts and budgets for the Major Projects division, tracking capital project costs against budget in Oracle Primavera.",
    ]),
]

FS = float(sys.argv[1]) if len(sys.argv) > 1 else 10.5
LEAD = FS * (float(sys.argv[2]) if len(sys.argv) > 2 else 1.4)
SB = float(sys.argv[3]) if len(sys.argv) > 3 else 5
out = f"Matthew_Biesen_Resume-{COMPANY}.pdf"
doc = SimpleDocTemplate(out, pagesize=letter, leftMargin=0.55*inch, rightMargin=0.55*inch,
                        topMargin=0.45*inch, bottomMargin=0.4*inch,
                        title=f"Matthew Biesen Resume - {COMPANY.replace('_', ' ')}", author="Matthew A. Biesen")
W = doc.width - 12  # the frame's usable width, so tables line up with body text
navy = colors.HexColor("#1F3A5F")
name = ParagraphStyle("n", fontName="Helvetica-Bold", fontSize=20, leading=24, alignment=1, textColor=navy)
contact = ParagraphStyle("c", fontName="Helvetica", fontSize=FS, leading=LEAD, alignment=1)
h = ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=FS+1.5, leading=LEAD+2, textColor=navy, spaceBefore=SB, spaceAfter=2)
body = ParagraphStyle("b", fontName="Helvetica", fontSize=FS, leading=LEAD)
job = ParagraphStyle("j", fontName="Helvetica-Bold", fontSize=FS, leading=LEAD, spaceBefore=4)
bul = ParagraphStyle("u", parent=body, leftIndent=12, bulletIndent=2)

def rule():
    t = Table([[""]], colWidths=[W], rowHeights=[1])
    t.setStyle(TableStyle([("LINEABOVE", (0, 0), (-1, -1), 0.8, navy)]))
    return t
S = []
def sec(t):
    S.append(Paragraph(t.upper(), h)); S.append(rule()); S.append(Spacer(1, 2))
def jobline(title, dates):
    t = Table([[Paragraph(title, job), Paragraph(dates, ParagraphStyle("d", parent=job, alignment=2))]],
              colWidths=[W*0.78, W*0.22])
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    S.append(t)

S.append(Paragraph("Matthew A. Biesen", name))
S.append(Paragraph(CONTACT, contact))
sec("Professional Summary"); S.append(Paragraph(SUMMARY, body))
sec("Core Skills")
for k, v in SKILLS:
    S.append(Paragraph(f"<b>{k}:</b> {v}", bul, bulletText="•"))
sec("Professional Experience")
for title, dates, bullets in JOBS:
    jobline(title, dates)
    for b in bullets:
        S.append(Paragraph(b, bul, bulletText="•"))
sec("Certifications &amp; Education")
jobline("Bachelor of Science (Cum Laude), 3.57 GPA — Bradley University, Peoria, IL", "May 2010")
S.append(Paragraph("Major: Philosophy &amp; Psychology &nbsp;|&nbsp; Minor: Business Management", ParagraphStyle("mi", parent=body, leftIndent=14)))
S.append(Paragraph("<b>CompTIA A+</b> (May 2026) &nbsp;|&nbsp; <b>Google IT Support Professional Certificate</b> (June 2026)", body))
doc.build(S)
print("built", out)
