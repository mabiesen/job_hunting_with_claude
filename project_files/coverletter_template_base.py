# Base cover letter generator.
# Usage: python coverletter_template_base.py [para_space=25] [bullet_space=17] [line_height_mult=1.47]
# Prints space used vs. available so you can tune spacing until the page is full.
import sys
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch

CONTACT = "[CITY_STATE] &nbsp;|&nbsp; [PHONE_NUMBER] &nbsp;|&nbsp; [EMAIL_ADDRESS]"
COMPANY = "COMPANY_NAME"   # underscores for spaces
DATE = "Month D, YYYY"
INTRO = ("Role-specific opening naming what the job demands. I bring 4+ years of ... "
         "I am excited to apply for the [title] role at [company]. Here is how my background aligns with your team's needs:")
ROWS = [
    ("Short label", "At Enova, ... At Percipia, ..."),
    ("Short label", "At NIPSCO, ..."),
    ("Short label", "Throughout my career, ..."),
]
CLOSE = ("Tie strengths to the company's actual products by name. Thank you for your time and consideration.")

FS = 12
SP = float(sys.argv[1]) if len(sys.argv) > 1 else 25
BSP = float(sys.argv[2]) if len(sys.argv) > 2 else 17
LM = float(sys.argv[3]) if len(sys.argv) > 3 else 1.47
out = f"Matthew_Biesen_Coverletter-{COMPANY}.pdf"
doc = SimpleDocTemplate(out, pagesize=letter, leftMargin=0.8*inch, rightMargin=0.8*inch, topMargin=0.55*inch, bottomMargin=0.5*inch,
                        title=f"Matthew Biesen Cover Letter - {COMPANY.replace('_', ' ')}", author="Matthew A. Biesen")
navy = colors.HexColor("#1F3A5F")
name = ParagraphStyle("n", fontName="Helvetica-Bold", fontSize=20, leading=24, alignment=1, textColor=navy)
contact = ParagraphStyle("c", fontName="Helvetica", fontSize=10.8, leading=14, alignment=1)
body = ParagraphStyle("b", fontName="Helvetica", fontSize=FS, leading=FS*LM, spaceAfter=SP)
S = [Paragraph("Matthew A. Biesen", name), Paragraph(CONTACT, contact)]
t = Table([[""]], colWidths=[doc.width-12], rowHeights=[1]); t.setStyle(TableStyle([("LINEABOVE", (0, 0), (-1, -1), 0.8, navy)]))
S += [Spacer(1, 6), t, Spacer(1, SP)]
for p in [DATE, "Dear Hiring Manager,", INTRO]:
    S.append(Paragraph(p, body))
bul = ParagraphStyle("u", parent=body, leftIndent=16, bulletIndent=4, spaceAfter=BSP)
for a, b in ROWS:
    S.append(Paragraph(f"<b>{a}:</b> {b}", bul, bulletText="•"))
S.append(Spacer(1, max(SP-BSP, 0)))
for p in [CLOSE, "Sincerely,<br/><br/>Matthew A. Biesen"]:
    S.append(Paragraph(p, body))
used = sum(f.wrap(doc.width, doc.height)[1] + f.getSpaceBefore() + f.getSpaceAfter() for f in S)
print("used", round(used), "avail", round(doc.height))
doc.build(S)

# Plain-text copy for application text boxes (labels in UPPER CASE, no bold)
with open(f"Matthew_Biesen_Coverletter-{COMPANY}.txt", "w", encoding="utf-8") as f:
    f.write("\n\n".join([DATE, "Dear Hiring Manager,", INTRO] +
                        [f"{a.upper()}: {b}" for a, b in ROWS] +
                        [CLOSE, "Sincerely,\nMatthew A. Biesen"]) + "\n")
