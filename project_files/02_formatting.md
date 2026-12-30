# 02 — Formatting
Layout reference: `resume_reference.py`. Blank starting scripts: `resume_template_base.py` and `coverletter_template_base.py`. All are in this folder (Python + reportlab).

## Resume
- PDF, exactly one page, page filled, body 10.5–12 pt (default 10.5 pt, Helvetica).
- File name: `Matthew_Biesen_Resume-[COMPANY_NAME].pdf` (underscores for spaces).
- Margins: 0.55" left/right, 0.45" top, 0.4" bottom.
- Header: "Matthew A. Biesen" in navy #1F3A5F, 20 pt bold, centered. Contact line centered: `[CITY_STATE] | [PHONE_NUMBER] | [EMAIL_ADDRESS]`. No headline/tagline.
- Section headings: uppercase, navy, bold, body size + 1.5 pt, with a thin navy rule under each.
- Section order: Professional Summary → Core Skills → Professional Experience → Certifications & Education. (Certifications may move above Core Skills for IT roles where A+ matters.)
- Core Skills: 3–5 bullets, each `<b>Label:</b> items`. Labels short and plain (e.g., "Onboarding", "Documentation"); few or no ampersands.
- Job lines: bold "Title — Company, City, ST" with dates right-aligned, then bullets.
- Fill the page by tuning font size (10.5–12), leading, and section spacing via the script's command-line arguments, not by adding filler. If content won't fit at 10.5 pt, trim bullets rather than shrinking the font.

### Fixed job lines
- Inventory Specialist — Walgreens, Michigan City, IN | May 2026 – Present
- Sr. Site Reliability / Software Engineer — Enova, Chicago, IL | Dec 2018 – Feb 2022 (may add "(Remote)" for remote jobs)
- VoIP Support Specialist — Percipia, Chicago, IL | Oct 2017 – Dec 2018
- Sr. Budget Analyst — NIPSCO/NiSource, Merrillville, IN | Oct 2013 – Dec 2016

### Certifications & Education
- Bachelor of Science (Cum Laude), 3.57 GPA — Bradley University, Peoria, IL | May 2010
- Whenever education takes two lines, the second line is indented.
- Major: Philosophy & Psychology | Minor: Business Management (always indented 14 pt under the degree line: `ParagraphStyle("mi",parent=body,leftIndent=14)`)
- CompTIA A+ (May 2026) | Google IT Support Professional Certificate (June 2026)

## Cover letter
- PDF, one full page, 12 pt body (Helvetica).
- File name: `Matthew_Biesen_Coverletter-[COMPANY_NAME].pdf` (underscores for spaces).
- Same navy name header and contact line as the resume, then a navy rule.
- Margins: 0.8" left/right, 0.55" top, 0.5" bottom.
- Order: date → "Dear Hiring Manager," → intro → 3 bullets with bold labels → closing → "Sincerely," + name.
- Fill the page by tuning paragraph spacing, bullet spacing and line height (script arguments).
