# Job Application Playbook (Public Version)
These are the rules Claude follows when it builds a resume or cover letter for me.

Private details have been replaced with `[ALL_CAPS]` placeholders, such as `[PHONE_NUMBER]`. To reuse a file, search for `[` followed by capital letters and fill in your own information.

| File | What it holds |
|---|---|
| project_instructions_current.md | The short project instructions Claude reads at the start of every chat |
| project_instructions_12_29_2026.md | The previous, longer version, kept for comparison |
| 01_workflow_and_rules.md | Step-by-step workflow, truthfulness rules, wording rules, cover letter rules |
| 02_formatting.md | Resume and cover letter layout, fonts, margins, file names, fixed job lines, education |
| 03_core_skills.md | Approved Core Skills wording and Excel/Office variants |
| 04_experience_bullets.md | Approved experience bullets per job |
| 05_candidate_facts.md | Outline of the fact sheet Claude checks claims against (details removed) |
| 06_job_search_criteria.md | Location, pay, freshness and role priorities for job searches |
| 07_resume_summaries.md | Summary structure, guardrails and pre-delivery check |
| 08_coverletter_bullets.md | Approved cover letter bullets |
| resume_template_base.py | Working resume generator (Python + reportlab) |
| coverletter_template_base.py | Working cover letter generator; prints a plain-text copy |
| resume_reference.py | A complete example resume, used as the layout reference |

The project instructions are deliberately short. They hold the rules that must never be missed and point Claude to the playbook for everything else, so each rule lives in one place.

Order of authority when files disagree: 03 and 04 (newest decisions) → 01 → 05 → old resume templates.
