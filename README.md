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

## A Two Part Project

Two goals had to be accomplished in order for my job application pipeline to be ideally automated:

1. **[Resume and Coverletter Revision](./RESUME_AND_COVERLETTER.md)** - Given a job description, I wanted resumes and coverletters to be automatically created/revised
2. **[Job Search and Skills/Criteria Matching](./JOB_SEARCH.md)** - The search for jobs and their validation against my skills, experience and additional employment criteria must be automated.

I chose to pursue resume and coverletter modification first, which turned out to be the best choice.  The experience and skills elucidated in this process provided a great base that would allow Claude to determine if future jobs were appropriate matches.

For further detail, please see the links above