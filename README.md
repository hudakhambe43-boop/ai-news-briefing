\# 🚀 Daily AI \& Tech News Intelligence Briefing (Claude Skill)



An automated \*\*Claude Agent Skill\*\* (`SKILL.md` + Python data collector) that aggregates, filters, and summarizes the last 24 hours of AI, software, and tech updates across \*\*GitHub Trending, TechCrunch, Hacker News, Reddit, X (Twitter), and Instagram\*\*.



Built as a portfolio project by \*\*\[Your Name]\*\* to demonstrate hybrid agentic workflows combining deterministic Python API scripts with LLM web search and structured synthesis.



\---



\## ✨ Features

\- \*\*GitHub Trending Tracker (`scripts/fetch\_news.py`):\*\* Queries the GitHub REST API for newly created AI, LLM, and Agent repositories in the last 24 hours, sorted by star velocity.

\- \*\*Multi-Platform Web Intelligence (`SKILL.md`):\*\* Orchestrates Claude's built-in Web Search across tech journalism, startup funding/layoff trackers, Reddit, X, and Instagram.

\- \*\*Noise Filtering \& Deduplication:\*\* Removes duplicate coverage, memes, and promotional spam into a scannable 6-category daily briefing.



\---



\## 📂 Project Structure

```text

ai-news-briefing/

├── SKILL.md              # Agent instructions, search strategy, and output formatting rules

├── README.md             # Project documentation

├── requirements.txt      # Python dependencies

└── scripts/

&#x20;   └── fetch\_news.py     # Python script fetching newly created AI repos via GitHub API

```



\---



\## 🛠️ How to Install \& Use This Skill



\### Option 1: Claude.ai (Web) or Claude Desktop

1\. Download or zip this repository folder into `ai-news-briefing.zip` (containing `SKILL.md` and `scripts/`).

2\. Open Claude and go to \*\*Settings > Capabilities\*\*.

3\. Ensure \*\*Code execution and file creation\*\* and \*\*Web search\*\* are toggled \*\*ON\*\*.

4\. Under \*\*Skills\*\*, click \*\*Upload skill\*\* and select `ai-news-briefing.zip`.

5\. Start a new chat and ask: \*"Give me my daily AI news briefing."\*



\### Option 2: Claude Code (CLI)

1\. Clone this repository into your global Claude skills directory:

&#x20;  ```bash

&#x20;  git clone https://github.com \~/.claude/skills/ai-news-briefing

&#x20;  ```

2\. Run `/ai-news-briefing` inside Claude Code.



\---



\## 📸 Sample Output
<img width="1740" height="6964" alt="hudakhambe43-boop github io_ai-news-briefing_" src="https://github.com/user-attachments/assets/416e879b-ca86-4025-b6c2-2803e45b190d" />




