# Job Hunting With Claude
This repo logs my experience using Claude as an assistant in my job search and application process.  It will also store the tools I have used throughout my journey.

The short version: Claude was not great at resume modification or job hunting out of the box.  It became useful once I gave it firm rules to work within, including a list of resume bullet points I had personally approved, a written playbook, and scripts that produce consistently formatted PDFs.  Eventually when the resume and coverletter issues were largely resolved I began focusing on the job hunt process itself, building a job scraping tool in python to reduce the cost of using Claude in browser and avoid some of the pitfalls that occur when Claude uses a connector.

## How My Journey Began
Job hunting has always been pretty... rough.  Even with extensive experience it is a time-consuming numbers game.  It requires hours upon hours of writing cover letters, weeding out poorly fitting jobs (job board search engines generally don't seem to favor the job seeker), and filling out long-winded applications that ask many of the same questions repeatedly.

For many years I could at least count on my resume as a static asset, showing a human reviewer my skills and experience.  Then came automated tools that filter or rank resumes based on keywords, and now these tools are 'on steroids' with the advent of AI.

In the course of my search for a new position it eventually became clear to me that mastering the job hunt now requires job seekers to adopt automation too.  Employers use it to manage application volume, so it stands to reason that candidates can use it to tailor a resume to the keywords those tools look for.  I wanted to spend less time on repetitive rewriting and more time finding the right roles, without giving up accuracy.

With such thoughts in mind, I set out to make Claude my job hunting assistant.  I purchased a $20 a month Pro account and started my journey.

## Getting Started With Claude

I began by creating a project in Claude, because I wanted all of my job related information stored in one place.  Two features made projects appealing:

- **Isolated memory.**  I did not want my 'normal' chats with Claude to influence any aspect of my job search or application process.
- **Access to desktop folders.**  Claude could read and write files on my computer, so every application I created could be stored for later review.  When I finally received interviews, I wanted to know with certainty what my resume said, what my cover letter said, and what the job description required.

Beyond this I knew nothing about Claude, and very little about the practical application of large language models in general.  I assumed that simply asking Claude to write a resume from prompts, or to enhance an existing resume, would be sufficient to get started.  I assumed that large language models surely knew basic resume rules, such as the one-page requirement.  I assumed that Claude would understand how to intelligibly summarize my experience.  I assumed many other things, all of which turned out to be untrue.

## The Immediately Obvious Problems

Claude projects allow you to provide project instructions which are read at the start of every new chat.  My initial prompt was pretty basic, something to the effect of:

```
You are an HR professional with 20 years industry experience, you know well how resumes and cover letters should be structured for a given job within a given industry.  You know what information is most relevant and what information should be set aside.   You are an expert in ATS and know exactly which words to incorporate into a resume or cover letter.

You have been provided with an example resume and cover letter, you should use these as examples of formatting and content for future resumes and cover letters.

Workflow will be as follows:
1. You will be provided a job description in chat.  You will review this job description for its required skills, keywords, and experience.
2. You will generate a pdf resume for user review.  This resume should strive to incorporate reference to the skills and keywords found in the job description.  The resume should be named CANDIDATE_NAME_Resume-COMPANY_NAME.
3. Once the user has approved the resume, you will create a cover letter
4. Once the user has approved the cover letter, you will create a folder to contain the resume, cover letter, and job description at C:\Users\...claude_job_apps\completed_job_apps.  The folder should be named COMPANY_NAME-JOB_TITLE.
```

### Formatting

I quickly discovered that Claude had no conception of what a good resume should look like, in my honest opinion.  The first few resumes were less than a page in length and the bullets were not indented.  A strangely formatted header was placed at the top indicating the positions I was seeking: "Technical Support | Software Support | Helpdesk".  The font was occasionally too large or too small.

### False claims

Far worse than the formatting, Claude was often lying about my experience in order to match job descriptions, making claims that were blatantly false.  I was not willing to send an employer anything untrue, so this was the most important problem to solve.

### Writing quality

Claude also grouped dissimilar ideas together to ensure that the keywords from the job description were fully covered.  Sometimes this was a single sentence with excessive 'and's, and sometimes it was a core skills bullet with an unusual ampersand in its title (like "operating systems & customer service").  At times the tone was poor too, with sentence choices that an adept English speaker would never make.

## Where That Left Me

Claude was not ready to create what I considered to be good resumes out of the box.  It was clear I would need to indicate what I wanted with more precision if I was to make progress and see Claude as a tool rather than a hindrance.
