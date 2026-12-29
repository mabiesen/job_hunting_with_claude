# Job Hunting With Claude
This repo logs my experience using Claude as an assistant in my job search and application process.  It will also store the tools I have used throughout my journey.

The short version: Claude was not great at resume modification or job hunting out of the box.  In the early stages, its use actually consumed more time and added more risk than manual effort.  It became useful once I gave it firm rules to work within, including a list of resume bullet points I had personally approved over time, a playbook, and scripts that Claude created to produce consistently formatted PDFs.  Eventually when the resume and coverletter issues were largely resolved I began focusing on the job hunt process itself, building a job scraping tool in python to reduce the cost of using Claude in browser and avoid some of the pitfalls that occur when Claude uses a connector.  Now I have a streamlined job application process that I find to be highly valuable.

## How My Journey Began
Job hunting has always been pretty... rough.  Even with extensive experience and valuable skills, the search for a new position is a time-consuming numbers game.  It requires hours upon hours of writing cover letters, weeding out poorly fitting jobs (job board search engines generally don't seem to favor the job seeker), and filling out long-winded applications that ask many of the same questions repeatedly.  For many years I could at least count on my resume as a static asset, showing a human reviewer my skills and experience.  Then came automated tools that filter or rank resumes based on keywords, and now these tools are 'on steroids' with the advent of AI.

In the course of my search for a new position it eventually became clear to me that mastering the job hunt now requires job seekers to adopt automation.  Employers use AI to manage application volume, it stands to reason that candidates should be leveraging technology as well.

With such thoughts in mind, I set out to make Claude my job hunting assistant.  I purchased a $20 a month Pro account and started my journey.

## Getting Started With Claude

I began by creating a project in Claude.  Two features made projects appealing:

- **Isolated memory.**  I did not want my 'normal' chats with Claude to influence any aspect of my job search or application process.
- **Access to desktop folders.**  Claude could read and write files on my computer, so every application I created could be stored for later review.  When I finally received interviews, I wanted to know with certainty what my resume said, what my cover letter said, and what the job description required.

Beyond this I knew nothing about Claude, and very little about the practical application of large language models in general.  I assumed that simply asking Claude to write a resume from prompts, or to enhance an existing resume, would be sufficient to get started.  I assumed that large language models surely knew basic resume rules, such as the one-page requirement.  I assumed that Claude would understand how to intelligibly summarize my experience.  I assumed many other things, all of which turned out to be untrue.

## My First Project and Its Pitfalls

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

Once these instructions were in the project, I would just open a new chat within the project, paste a job description, and wait for Claude to output a resume for my review.

### Formatting Issues

I quickly discovered that Claude had no conception of what a good resume should look like, in my honest opinion.  The first few resumes were less than a page in length and the bullets were not indented.  A strangely formatted header was placed at the top indicating the positions I was seeking: "Technical Support | Software Support | Helpdesk".  The font was occasionally too large or too small.  Even with the resume I loaded as a template, it still seemed that Claude was making its own aesthetic choices.

### False claims

Far worse than the formatting, Claude was often lying in order to match job descriptions, making claims that were blatantly false.  It would frequently stretch my years of experience and declare I had professional experience that I had never acquired.  It would also mis-remember my experience on occasion, suggesting that skills acquired under one employer were actually acquired under another.

### Writing quality

Claude also grouped dissimilar ideas together to ensure that the keywords from the job description were fully covered.  Sometimes this was a single sentence with excessive 'and's, and sometimes it was a core skills bullet with an unusual ampersand in its title (like "operating systems & customer service").  Claude's overuse of semicolons in job experience bullets was so bad that I eventually had to tell Claude blatantly not to use them.  At times the tone was poor too, using phrases that an adept English speaker would never make.


## Revising Project Guidelines

From my experience it was clear Claude was not ready to create what I considered to be good resumes out of the box.  In order for this tool to be valuable to me I would need to indicate what I wanted with greater precision.

Part of this process was fluid:  in the course of resume creation I would try to make apparent to Claude my likes and dislikes in conversation.  Part of this process involved directly modifying project instructions.

### Formatting

Formatting was the easiest first win.  I gave Claude a series of explicit rules to follow:

* Resumes should always be one page in length
* The page should be filled, no white space left at the bottom
* Font size should always be between 10.5 and 12 point font to insure readability
* There should be no tagline indicating job titles
* etc.

The list was not exhaustive but it was sufficient to begin the correction process.  With a more consistent format I was able to talk to Claude in conversation about the format choices I liked and disliked, explicitly asking Claude to remember important formatting choices.

New rules emerged which Claude remembered, and eventuallly wrote down in a playbook for my review:

* Core Skills: 3–5 bullets, each <b>Label:</b> items. Labels short and plain (e.g., "Onboarding", "Documentation"); few or no ampersands.
* Job lines: bold "Title — Company, City, ST" with dates right-aligned, then bullets.
* Margins: 0.55" left/right, 0.45" top, 0.4" bottom.
* Section order: Professional Summary → Core Skills → Professional Experience → Certifications & Education. (Certifications may move above Core Skills for IT roles where A+ matters.)

Occasionally Claude makes poor indent choices as regards my education section, but the formatting issues have largely been controlled.  The mistakes Claude makes are easily fixed, and if they go unnoticed its because they are barely noticeable.


### Content

Resume content was much more difficult to get under control.  I wanted Claude to change wording to match job descriptions, but at the same time I wanted to dodge many of the grammar and category errors Claude was known to make. Eventually I settled on a strategy: 

1. Allow the summary to remain fluid.  Let Claude make its own grammar choices and just correct accordingly, understanding that the summary line is important for hooking resume reviewers.
2. Lock in on core skills and core skill titles.  No longer should Claude be allowed to select core skills randomly, they should come from an approved list, the same with the core skill bullet titles. 
3. Job experience should also come from an approved list.
4. To add to the core skills and job experience lists, Claude MUST explicitly ask about my experience and skills.

By this time I had already submitted many resumes, the templates for these resumes still resided in Claude's memory; so in order to initially populate the lists of approved skills and experience bullets I asked Claude to create a spreadsheet of all known skills/experiences where I could offer my approval or disapproval.  At first I tackled the core skills as this was an easy win, choosing my favorite phrasing for each skill and insuring that it was grouped under an appropriate skill title.  Then I went through my job experience bullets and did the same. 

The process of reviewing old resumes was long but the payout was tremendous.  I no longer have to worry about grammatical mistakes in my experience bullets, I rarely notice any flaw in skill categorization (though such flaws do still happen), and Claude no longer lies about my skills or experience; it can look to my approved skills/experience and its own memory, and it can ask me questions if it thinks I may have a skill that is not being properly expressed. 
