# 🤖 DevFlowBot — AI-Powered PR Review Agent

> Autonomous AI agent that automates frontend development workflows — from email request to Pull Request — powered by Google Gemini, with human-in-the-loop approval gates and iterative refinement.

[![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org/)
[![Gemini](https://img.shields.io/badge/Google_Gemini-886FBF?style=flat-square&logo=google&logoColor=white)](https://ai.google.dev/)
[![GitHub API](https://img.shields.io/badge/GitHub_API-181717?style=flat-square&logo=github&logoColor=white)](https://docs.github.com/en/rest)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)

---

## 🎯 Problem Statement

Manual code review and PR creation workflows are slow and error-prone. DevFlowBot automates the entire pipeline: receive a task via email → analyze requirements → generate code → run QA → open a PR → iterate based on human feedback — reducing turnaround from days to minutes.

## ✨ Key Features (V1.1)

- **Email-Driven Workflow** — Initiates tasks via email (Subject: "Fix Header", Body: "Make it sticky")
- **Smart Intent Classification** 🧠 — LLM-based classification distinguishing "Approve", "Reject", and "Refinement" intents
- **Context-Aware Refinement** — Developers reply with feedback ("Change color to blue"), agent iterates autonomously
- **Security First**:
  - **Sentinel Agent** — Scans incoming requests for secrets (API keys) and scope creep
  - **Allowlist** — Only processes emails from authorized users
- **Human-in-the-Loop** — Approval gate pauses for Developer "APPROVE" or "REJECT"
- **Token Tracking** — Logs API token usage per ticket for cost management
- **Repo-Agnostic** — Works with any GitHub repository

## 🏗️ Architecture

```
┌─────────────┐     ┌─────────────┐     ┌──────────────┐
│   Email      │     │  Sentinel   │     │    Brain     │
│   Client     │────▶│   Agent     │────▶│  (Gemini AI) │
│  (IMAP/SMTP) │     │  (Security) │     │              │
└─────────────┘     └─────────────┘     └──────┬───────┘
                                                │
                    ┌─────────────┐     ┌───────▼──────┐
                    │  Refinement │◀───▶│    Tools     │
                    │    Agent    │     │  (Git & FS)  │
                    └──────┬──────┘     └──────┬───────┘
                           │                    │
                    ┌──────▼────────────────────▼──────┐
                    │        GitHub PR (Auto-created)    │
                    │    ┌──────────────────────────┐   │
                    │    │ Human Approval Gate       │   │
                    │    │ APPROVE / REJECT / REFINE │   │
                    │    └──────────────────────────┘   │
                    └───────────────────────────────────┘
```

## 📂 Repository Structure

```
├── agent_roles/          # Persona definitions (System Prompts)
├── docs/                 # Documentation & Architecture guides
├── brain.py              # AI Core: Google Gemini LLM interface
├── dashboard.py          # Dashboard Logger (JSON)
├── email_ops.py          # Outlook/IMAP/SMTP Email Client
├── main.py               # Main Event Loop & State Machine
├── refinement_agent.py   # Specialist Agent for iterative code fixes
├── state.py              # JSON Database Manager (db.json)
├── tools.py              # Git & File System Tools
└── requirements.txt
```

## 🚀 Quick Start

```bash
git clone https://github.com/chinmay-dhok/DevFlowBot.git
cd DevFlowBot

python -m venv venv && source venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
# Edit .env with your Gemini API key, email credentials, and GitHub token

python main.py
```

## 📬 Author

**Chinmay Dhok** — Senior Information Security Analyst
- [LinkedIn](https://linkedin.com/in/chinmaydhok) | [GitHub](https://github.com/chinmay-dhok)

## 📝 License

MIT License — see [LICENSE](./LICENSE) for details.
