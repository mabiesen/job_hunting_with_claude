# My Job Search Project and Its Pitfalls

With resumes and cover letters under control, I turned to the other half of the problem: finding jobs worth applying to. My goal was a short daily list of recent postings that I was qualified for, that paid enough, and that I could actually commute to or work remotely from my state.

My first approach was the obvious one: ask Claude to do it. Claude can connect to job boards like Indeed and ZipRecruiter through web connectors, and it already knew my background from the resume work. I asked for jobs in chat, and later set up scheduled tasks to run the same searches every weekday morning.

## Poor Matches

Claude was quick to recommend jobs it hadn't vetted. One search ranked a job first that required 5–7 years of experience I don't have. A "remote" job on another list was only open to California residents. I even had a resume built for a posting that turned out to be months old.

The pattern was the same one I saw with resumes: when Claude didn't check something, it didn't tell me. It just handed me a confident list.

## Unreliable Connectors

The connectors were convenient, but I never fully trusted what came back:

- Some descriptions couldn't be read at all, which makes judging fit impossible.
- The Indeed connector didn't say whether a job was a quick apply or a redirect to the company's site.
- ZipRecruiter's paging kept repeating the same second page, so only about 20 results per search were reachable.

Having Claude search the job boards in my browser got around some of this, but it was slow. Claude has to load and read each page one at a time.

## Usage Costs

This was the dealbreaker. My first scheduled setup ran a separate task for each job category, and it burned over 16% of my weekly Claude usage. That is a steep price for a list with bad matches on it, and it was usage I needed for resumes and cover letters.

# Revising My Approach

Two things had to change. Claude needed explicit criteria, and it needed to stop doing work that a simple script could do for free.

## Search Criteria

Just as I had done for resumes, I wrote my preferences into the [playbook](./project_files/06_job_search_criteria.md):

- **Location:** within a set commute of home, or remote and truly open to residents of my state.
- **Pay:** a preferred rate and a hard minimum. Jobs that don't list pay can stay.
- **Freshness:** the last 24 hours is ideal. Anything older than 2 weeks is dropped.
- **Priority:** software support and help desk first, then customer service, then software development.
- **Read before judging:** Claude must read the full description before it decides whether a job fits.

That last rule matters most. A job title says very little about what a job requires.

## Building a Scraper

Next, I built a job scraper in Python. Collecting postings is repetitive work that doesn't require any intelligence, so there was no reason to spend Claude usage on it. The scraper does the following:

1. **Search:** uses the [JobSpy](https://github.com/speedyapply/JobSpy) library to search Indeed and LinkedIn for 18 job titles, both near home and remote.
2. **Filter:** removes duplicates, jobs in other countries, jobs outside my salary range, and titles with words like "senior" or "director".
3. **Save:** writes everything to a single CSV, including the full description wherever one is available.

ZipRecruiter was the exception, since I never got JobSpy to return any of its jobs. Instead, Claude searches ZipRecruiter through its connector and hands the results to my scraper, which opens the links and collects the descriptions. To make that possible, I set the scraper up as a local MCP server, which is a way of giving Claude access to tools that run on my own computer. I can now start everything with one request:

```text
Search ZipRecruiter for remote IT Support and Help Desk jobs from the last day, get all the pages, then run them through job-pipeline and show me the best matches.
```

The scraper has limits of its own. LinkedIn regularly blocks some of the searches for making too many requests, and most of its jobs come back without a description. ZipRecruiter sometimes shows a bot check, at which point the scraper stops opening its pages.

## Testing Local Models for Job Matching

The scraper solved collection, but it left me with hundreds of jobs to sort through. Before handing that work to Claude, I wanted to know if a free model running on my own computer could judge job fit instead. I used [Ollama](https://ollama.com) to test two approaches:

1. **Embeddings and cosine similarity:** an embedding model converts my resume and each job description into vectors, and cosine similarity measures how close the two are in meaning. The closer the score is to 1, the better the match should be.
2. **A local chat model:** a small model (Qwen 2.5 7B) is given my approved skills and experience bullets, reads a posting, and fills in a scorecard covering duties, skills, seniority and missing requirements. A script then turns those answers into a fit score.

I found both wanting. Cosine similarity was the easier one to measure. In my first ranked search, about 80% of jobs scored between 0.63 and 0.73, good or bad. When Claude later read and graded the same jobs, only 4 of the 20 highest-scoring jobs turned out to be good matches, and 10 of them had been ruled out entirely. Switching from `nomic-embed-text` to a Qwen embedding model didn't solve the problem.

The reason makes sense in hindsight. Cosine similarity measures whether two documents are about similar things, not whether I'm qualified. A help desk job that requires a license I don't have still looks a lot like my resume. I removed the score from the scraper, and the chat model didn't replace Claude either.

## Letting Claude Do the Judging

Reading a description and deciding whether I'm a realistic candidate is where Claude earns its keep. Once the scraper finishes, Claude reads the description and location of each job in the CSV, then adds a grade and a short note explaining it:

| Grade | Meaning |
|---|---|
| A | Strong match, apply first |
| B | Good match with a gap or two |
| C | A stretch |
| D | Poor match |
| X | Ruled out: wrong location, too old, or already applied |
| Unread | No description came through, so it was not graded |

The notes are as useful as the grades. They tell me which of my experience fits, what I'm missing, and what to confirm before applying. "Unread" is important too, because it keeps Claude from guessing.

Because Claude is reading a file instead of browsing job boards, this uses far less of my plan than the old searches did.

# Where Things Stand

Here is what one recent run looked like, covering the previous 3 days:

| Step | Jobs |
|---|---|
| Found by 36 searches on Indeed and LinkedIn | 964 |
| Left after removing duplicates | 585 |
| Left after filters, plus 10 from ZipRecruiter | 361 |
| Graded A or B by Claude | 36 |

Going from 964 results to 36 is the whole point. I review those 36, pick the ones I want, and send them into the [resume and cover letter workflow](./RESUME_AND_COVERLETTER.md).

The lessons were close to the ones I learned with resumes:

1. **Write the criteria down.** Claude can't honor a commute limit or a pay floor it doesn't know about.
2. **Use scripts for the repetitive work.** Searching, filtering and removing duplicates don't need AI, and they shouldn't cost any usage.
3. **Save Claude for judgment.** It is at its best when it reads a full description and compares it to verified experience.
4. **Make gaps visible.** A job that couldn't be read should say so, not disappear or get a guess.
