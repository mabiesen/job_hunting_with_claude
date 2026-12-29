# Job Hunting With Claude

This repo documents my experience using Claude as a job search and application assistant, along with the tools and workflows I built along the way.

**The short version:** Out of the box, Claude was not good at tailoring resumes or hunting for jobs. Early on, it actually cost me more time and introduced more risk than doing everything manually. It only became genuinely useful once I boxed it in with strict rules: a playbook, a locked-down list of resume bullets I had personally approved, and scripts to generate consistently formatted PDFs. Once the resume and cover letter workflow stabilized, I shifted focus to the search itself, building a Python job scraper to cut down on in-browser Claude usage and avoid the pitfalls of using web connectors. The result is a streamlined application pipeline that saves real time.

## How My Journey Began

Job hunting has always been a grind. Even with solid experience and marketable skills, finding a new role turns into a time-consuming numbers game: writing cover letters, wading through poorly matched listings on job boards that rarely favor the candidate, and filling out repetitive applications. For years, a resume was at least a static asset meant for a human reviewer. Then came automated keyword filtering and ranking systems—and with AI, those tools are now on steroids; a static resume is now often ineffective for many roles/companies.

It eventually became clear that competing in the modern job market means adopting automation on the candidate side, too. If employers use AI to manage application volume, it stands to reason that job seekers should use technology to keep up.

With that in mind, I signed up for a $20/month Claude Pro plan and set out to build a job-hunting assistant.

## Getting Started With Claude

I started by creating a dedicated **Claude Project**, which offered two features that immediately stood out:

- **Isolated memory:** I didn't want everyday chats bleeding into my job search or influencing my applications.
- **Local folder access:** Claude could read and write files directly on my computer, keeping every application archived for later review. Once interviews started rolling in, I wanted to know with certainty what my resume said, what my cover letter claimed, and what the job description asked for.

Beyond those basics, I knew very little about Claude or the practical quirks of large language models. I assumed I could simply prompt Claude to write or tailor a resume and get a usable result. I assumed it understood foundational resume conventions, like sticking to one page, and that it could summarize my background coherently. All of those assumptions turned out to be wrong.

## My Resume Revision Project and Its Pitfalls

Claude Projects let you define persistent instructions that load at the start of every new chat. My first prompt was pretty standard:

```text
You are an HR professional with 20 years of industry experience. You know how resumes and cover letters should be structured for a given role and industry, what information is most relevant, and what should be left out. You are an expert in ATS and know exactly which keywords to incorporate into a resume or cover letter.

You have been provided with an example resume and cover letter. Use them as templates for formatting and content going forward.

Workflow:
1. I will paste a job description in chat. Review it for required skills, keywords, and experience.
2. Generate a PDF resume for review that incorporates relevant skills and keywords from the job description. Name it: CANDIDATE_NAME_Resume-COMPANY_NAME.
3. Once I approve the resume, write a cover letter.
4. Once I approve the cover letter, save the resume, cover letter, and job description in a folder named COMPANY_NAME-JOB_TITLE inside C:\Users\...\claude_job_apps\completed_job_apps.
```

With those instructions in place, my workflow was simple: open a new chat in the project, paste a job description, and wait for Claude to generate a resume.

### Formatting Issues

It quickly became clear that Claude had no real instinct for what a clean resume looks like. Early outputs ran under a page with unindented bullets, inconsistent font sizes, and awkward title taglines at the top (e.g., `"Technical Support | Software Support | Helpdesk"`). Even with a reference resume uploaded as a template, Claude kept making its own aesthetic choices.

### False Claims

Far worse than the formatting, Claude routinely fabricated details to match job descriptions. It stretched my years of experience, claimed professional expertise I didn't have, and occasionally misattributed skills from one employer to another.

### Writing Quality

To hit every keyword in a job description, Claude often jammed unrelated concepts together. Sometimes that meant run-on sentences overloaded with "and"; other times it produced awkward core skill labels with unnatural ampersands (like `"Operating Systems & Customer Service"`). It also leaned so heavily on semicolons inside experience bullets that I eventually had to ban them outright. Overall, the phrasing frequently felt stilted—not the way a fluent professional actually writes.

## Revising Project Guidelines

Claude clearly wasn't ready to produce strong resumes without guardrails. To make it reliable, I had to spell out my preferences much more explicitly. Some of that happened organically during resume reviews in chat, and some of it went directly into the project instructions.

### Formatting

Formatting was the easiest first win. I introduced a baseline set of hard rules:

- Always keep resumes to **one page**.
- **Fill the page** evenly without leaving large blank space at the bottom.
- Keep font sizes between **10.5 and 12 pt** for readability.
- **No job-title tagline** beneath the header.

That baseline wasn't exhaustive, but it was enough to stop the worst inconsistencies. As I reviewed subsequent drafts, I explicitly told Claude to remember the layout choices I liked and disliked. Over time, those preferences solidified into a written playbook:

- **Core Skills:** 3–5 bullets formatted as `**Label:** items`. Keep labels short and plain (e.g., `Onboarding`, `Documentation`), with few or no ampersands.
- **Job Lines:** Bold `Title — Company, City, ST` with dates right-aligned, followed by bullet points.
- **Margins:** `0.55"` left/right, `0.45"` top, `0.4"` bottom.
- **Section Order:** `Professional Summary → Core Skills → Professional Experience → Certifications & Education` (with Certifications allowed above Core Skills for IT roles where A+ matters).

Claude still makes the occasional minor indentation quirk in the education section, but formatting is largely solved. Any remaining slips are quick to fix—and subtle enough that they rarely stand out.

### Content

Content was much harder to rein in. I still wanted Claude to tailor wording to each job description, but without introducing grammar issues, awkward skill groupings, or outright fabrications. I eventually landed on a four-part strategy:

1. **Keep the summary flexible.** The opening summary is what hooks a reviewer, so I let Claude draft it freely and edit as needed.
2. **Lock down Core Skills and labels.** Claude can no longer invent skill items or categories on the fly; both must come from an approved list.
3. **Lock down experience bullets.** Every job experience bullet must also be pulled from an approved list.
4. **Require permission to add new material.** If Claude wants to add a skill or experience bullet, it *must* explicitly ask me first.

By this point I had already generated plenty of resumes, and their contents were still sitting in Claude's memory. To build my initial approved lists, I had Claude export all known skills and experience bullets into a spreadsheet so I could review them line by line. I started with the Core Skills—picking the strongest phrasing for each item and placing it under a clean category—then did the same for every experience bullet.

Auditing old resumes took real effort, but the payoff was immediate. I no longer have to hunt for awkward grammar in my experience bullets, category mismatches are rare, and Claude has stopped fabricating my background. Instead, it pulls strictly from verified material—and asks when it suspects I have a relevant skill that isn't captured yet.


## Concerning Coverletters

The lessons learned and the path toward correcting Claude errors was largely the same with coverletters:

1. **Formatting should involve hard definitions.** There is no need to have variant formatting across coverletters.
2. **Lock down bullet titles/paragraphs.** Selection should be confined to approved bullet lists.
3. **Require permission to add new material.** New bullet phrasing/material is fine but only with explicit approval.
4. **Keep opening and closing summaries flexible.** Claude should have the freedom to cater these sections closely to the job/employer at hand.
