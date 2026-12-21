<p align="center">
  <a href="https://jonginchoi.vercel.app"><img src="https://raw.githubusercontent.com/nopgae/nopgae/main/banner.svg" width="100%" alt="Jongin Choi"/></a>
</p>

<p align="center">
  <a href="https://jonginchoi.vercel.app"><img src="https://img.shields.io/badge/Portfolio-jonginchoi.vercel.app-bef264?style=flat-square&labelColor=18181b"/></a>
  <a href="mailto:jic.jonginchoi@gmail.com"><img src="https://img.shields.io/badge/Email-jic.jonginchoi%40gmail.com-e4e4e7?style=flat-square&labelColor=18181b"/></a>
  <a href="https://www.linkedin.com/in/jongin-choi"><img src="https://img.shields.io/badge/LinkedIn-jongin--choi-bef264?style=flat-square&logo=linkedin&logoColor=bef264&labelColor=18181b"/></a>
</p>

<p align="center">
I build AI agents that work on real data: tools they can call (MCP), code that checks their output, and evals that show where they fail.<br/>
Applied Data Science, Penn State (B.S. 2025) · back in Seoul after 13 years in the US · Korean / English
</p>

---

### `01` What I do

- **Give agents real tools** — MCP servers and Agent Skills on top of my own data pipelines, so Claude answers from ~79K public auction records instead of guessing ([used-car-compare](https://github.com/nopgae/used-car-compare))
- **Keep model output grounded** — if the model says a requirement is met but the evidence it quotes is not in my facts ledger, code overrides it; drafts with numbers or tools not in the ledger fail ([job-apply-agent](https://github.com/nopgae/job-apply-agent))
- **Evaluate, then fix the biggest failure** — small labeled eval sets, failure analysis, CI that fails below the bar (claim checker recall 0.52 → 0.72; agent eval 10/10 on tool choice and numbers)
- **Run several agents with review gates** — leader / worker / auditor Claude Code sessions, shared rule files, nothing leaves the machine before REVIEW READY → APPROVED ([casebook](https://github.com/nopgae/agent-orchestration-casebook))
- **Collect, model, ship** — scrapers and API pipelines, honest baselines and walk-forward validation, small apps with tests and CI

<sub>Recent projects were written with Claude Code. I run and test every change before it lands.</sub>

### `02` Stack

<p>
  <img src="https://img.shields.io/badge/Claude%20Code-18181b?style=flat-square&logo=claude&logoColor=bef264"/>
  <img src="https://img.shields.io/badge/MCP-18181b?style=flat-square&logo=modelcontextprotocol&logoColor=bef264"/>
  <img src="https://img.shields.io/badge/Python-18181b?style=flat-square&logo=python&logoColor=bef264"/>
  <img src="https://img.shields.io/badge/TypeScript-18181b?style=flat-square&logo=typescript&logoColor=bef264"/>
  <img src="https://img.shields.io/badge/SQL-18181b?style=flat-square&logo=sqlite&logoColor=bef264"/>
  <img src="https://img.shields.io/badge/PyTorch-18181b?style=flat-square&logo=pytorch&logoColor=bef264"/>
  <img src="https://img.shields.io/badge/Hugging%20Face-18181b?style=flat-square&logo=huggingface&logoColor=bef264"/>
  <img src="https://img.shields.io/badge/scikit--learn-18181b?style=flat-square&logo=scikitlearn&logoColor=bef264"/>
  <img src="https://img.shields.io/badge/pandas-18181b?style=flat-square&logo=pandas&logoColor=bef264"/>
  <img src="https://img.shields.io/badge/Playwright-18181b?style=flat-square&logo=playwright&logoColor=bef264"/>
  <img src="https://img.shields.io/badge/FastAPI-18181b?style=flat-square&logo=fastapi&logoColor=bef264"/>
  <img src="https://img.shields.io/badge/Next.js-18181b?style=flat-square&logo=nextdotjs&logoColor=bef264"/>
  <img src="https://img.shields.io/badge/MySQL-18181b?style=flat-square&logo=mysql&logoColor=bef264"/>
  <img src="https://img.shields.io/badge/Docker-18181b?style=flat-square&logo=docker&logoColor=bef264"/>
  <img src="https://img.shields.io/badge/GitHub%20Actions-18181b?style=flat-square&logo=githubactions&logoColor=bef264"/>
</p>

### `03` Selected work

| Project | What it is | Stack |
|---|---|---|
| **[used-car-compare](https://github.com/nopgae/used-car-compare)** | Government vehicle auction prices (~79K records): daily pipeline → walk-forward validated price estimate (median error 24–27%) → web app → MCP server (7 tools, incl. doc search with quote verification) + Agent Skill. [Replays of real agent runs](https://nopgae.github.io/used-car-compare/agent/) | TypeScript · Next.js · MySQL · MCP · Actions |
| **[job-apply-agent](https://github.com/nopgae/job-apply-agent)** | Job-search automation where the model is checked in code: requirement matching whose quoted evidence must exist in a facts ledger, and a claim checker with an eval set and CI (recall 0.52 → 0.72). Submissions stay human-approved | Python · claude -p · Actions |
| **[agent-orchestration-casebook](https://github.com/nopgae/agent-orchestration-casebook)** | How I run leader / worker / auditor Claude Code sessions, and four incidents with the rule or code that fixed each | Claude Code |
| **[claude-plugins](https://github.com/nopgae/claude-plugins)** | My skills and MCP servers packaged as a Claude Code plugin marketplace — install with two commands; validated and install-tested | Claude Code plugins · MCP |
| **[starbucks-parking-finder](https://github.com/nopgae/starbucks-parking-finder)** | Finds Starbucks branches in Korea with parking. The search is also an MCP tool (`find_parking`) and an Agent Skill; API with parser tests and CI | TypeScript · Python · MCP · Playwright |
| **[feelreel-mini](https://github.com/nopgae/feelreel-mini)** | Small-scale public recreation of the FeelReel lab pipeline I supported as an RA: Reddit image posts → GoEmotions pseudo-labels → LLaVA 7B extracts the image elements behind each emotion | PyTorch · Hugging Face · PRAW · Ollama |
| **[reddit-sentiment-roberta](https://github.com/nopgae/reddit-sentiment-roberta)** | End-to-end sentiment pipeline over 563 posts from 7 e-commerce, Korean tech and logistics subreddits — collection, RoBERTa batch inference, aggregation, charts | PyTorch · Hugging Face · Plotly |
| **[lyrics-overlay](https://github.com/nopgae/lyrics-overlay)** | macOS always-on-top synced lyrics overlay for MP3 and YouTube Music (LRC / LRCLIB) | Swift · macOS |

<sub>More on the portfolio site → <a href="https://jonginchoi.vercel.app">jonginchoi.vercel.app</a></sub>

### `04` Research

**Research Assistant · Penn State Data Science Lab** · Jun 2024 – Mar 2025<br/>
Data side of FeelReel, a multimodal emotion benchmark of Reddit images and comments (project dataset: 400K+ images, 5M+ comments). Collected and organized Reddit data through the project pipeline and built the MTurk survey page for human evaluation.

---

<p align="center"><sub>Seoul · Korean / English · <a href="https://jonginchoi.vercel.app">jonginchoi.vercel.app</a></sub></p>
