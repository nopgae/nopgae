<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/nopgae/nopgae/main/hero-dark.svg">
  <img src="https://raw.githubusercontent.com/nopgae/nopgae/main/hero-light.svg" width="100%" alt="Jongin Choi (최종인). I build AI agents, and the code that checks them. Example: the model marks a job requirement as met, but its quote is not in the facts file, so code changes the verdict to unmet.">
</picture>

The example above is how [job-apply-agent](https://github.com/nopgae/job-apply-agent) works: if the model's quoted evidence is not in my facts file, code overrides the model.

**[Portfolio](https://jonginchoi.vercel.app)** · **[Resume (PDF)](https://github.com/nopgae/resume/blob/main/JonginChoi_Resume.pdf)** · **[이력서 (PDF)](https://github.com/nopgae/resume/blob/main/JonginChoi_Resume_KO.pdf)** · **[LinkedIn](https://www.linkedin.com/in/jongin-choi)** · **[jic.jonginchoi@gmail.com](mailto:jic.jonginchoi@gmail.com)**

Applied Data Sciences, Penn State (B.S. 2025). Based in Seoul after 13 years in the US. Native-level Korean and English.

## Start here

### [used-car-compare](https://github.com/nopgae/used-car-compare)

What will a car sell for at a Korean government auction? A web app and an MCP server over about 79,000 public auction records.

- Price estimate tested on later data only: median error **24–27%**, against 34–48% for the simpler method on the same cars
- Seven tools an agent can call, including one that checks whether a quote really appears in the docs
- [Watch recorded agent runs](https://nopgae.github.io/used-car-compare/agent/), step by step

### [job-apply-agent](https://github.com/nopgae/job-apply-agent)

Matches job postings against my experience, and checks cover-letter drafts for claims I cannot back up.

- The claim checker catches **72%** of unsupported sentences, up from 52%, measured on 42 test sentences. It wrongly flags 1 of 13 good ones
- CI fails if those numbers drop below the bar

### [agent-orchestration-casebook](https://github.com/nopgae/agent-orchestration-casebook)

What went wrong when I ran several Claude Code sessions as leader, workers and auditor, and the rule or code that fixed each incident.

### [claude-plugins](https://github.com/nopgae/claude-plugins)

The car-auction and Starbucks-parking tools, packaged so you can install them in Claude Code with two commands.

## More work

| Project | What it does |
|:--|:--|
| [starbucks-parking-finder](https://github.com/nopgae/starbucks-parking-finder) | Finds Starbucks stores in Korea with parking, from 2,212 stores' own notices. Also an MCP tool |
| [lyrics-overlay](https://github.com/nopgae/lyrics-overlay) | Synced lyrics that float over your Mac desktop, for MP3s and YouTube Music. Swift |
| [feelreel-mini](https://github.com/nopgae/feelreel-mini) | Finds which parts of an image trigger an emotion. A small public version of the lab project below |
| [reddit-sentiment-roberta](https://github.com/nopgae/reddit-sentiment-roberta) | Collects and scores the sentiment of 563 posts from 7 subreddits |

**Research.** Research assistant at Penn State Data Science Lab, June 2024 to March 2025. I collected and organized Reddit data for FeelReel, an image-and-comment emotion benchmark, and built the survey page for human ratings.

**Tools I use.** Python, TypeScript, SQL · Claude Code, MCP · PyTorch, Hugging Face, scikit-learn · FastAPI, Next.js, MySQL · Docker, GitHub Actions, Azure VM

Recent projects were written with Claude Code. I run and test changes before they land.
