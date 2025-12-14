# 🧠 DevFlowBot-Gemini-3-Pro-GitHubPR Agent: Project Constitution (LLM.md)

> **Note to AI Agents**: This file contains the core context, architectural rules, and coding standards for the `DevFlowBot-Gemini-3-Pro-GitHubPRAgent` project. Read this before proposing changes.

---

## 1. Project Overview
**DevFlowBot-Gemini-3-Pro-GitHubPR** is a localized, autonomous AI agent designed to act as a "Junior Frontend Developer".
*   **Input**: Emails (IMAP).
*   **Brain**: Google Gemini Flash/Pro (via `google-genai`).
*   **Output**: GitHub Pull Requests.
*   **Core Philosophy**: "Human-in-the-loop" — The agent never commits to main without explicit developer approval (via email reply).

## 2. Architecture & Patterns
*   **Entry Point**: `main.py` is the single source of truth. It runs a persistent `while True` loop state machine.
*   **State Management**: `state.py` manages a JSON database (`db.json`) to persist ticket states across restarts. **Do not introduce SQL databases.**
*   **Sync Logic**: We use a single local repo clone.
    *   **New Tickets**: Trigger `git pull` (Fresh start).
    *   **Refinement**: Uses local state (Dirty tree).
*   **Asyncio**: All network/LLM calls should be async where possible, but `main.py` loop is synchronous for simplicity in this version (with `asyncio.run` for specific calls).

## 3. Coding Standards (Python)
*   **Type Hinting**: Encouraged but not strict.
*   **Error Handling**: Aggressive `try-except` blocks in the main loop to prevent crashes. The agent must *never* die; it should log the error and continue polling.
*   **Security**: code must *never* log `AGENT_PASS` or `GOOGLE_API_KEY` to the console or `dashboard_log.json`.
*   **Imports**: Keep imports clean. Use `dotenv` for secrets.

## 4. Key Workflows
### A. The "Smart" Loop
1.  **Ingress**: Poll Email.
2.  **Sentinel**: Check for malicious intent (Prompt Injection/Secrets).
3.  **Plan**: LLM generates a plan.
4.  **Execute**: LLM generates code -> `tools.write_file`.
5.  **Refine**: Developer replies -> LLM Classifies Intent (`APPROVE`, `REJECT`, `FEEDBACK`) -> Action.

### B. Logging
*   **Operational**: Console output (print).
*   **Audit**: `dashboard_log.json` (Structured data for UI dashboard).

## 5. Deployment
*   The project is designed to run locally on a developer's machine or a VM.
*   Credentials live in `.env` (Never commit this).

---

---

## 6. Onboarding New Repos (Standard Procedure) 🚀
To enable DevFlowBot-Gemini-3-Pro-GitHubPR to understand a new repository, you should add a **`LLM.md`** file to its root.
This file acts as a "ReadMe for the Agent".

**How to generate it:**
Run the following prompt in a context-window-capable LLM (like Gemini 1.5 Pro) regarding the target repo, and save the output as `LLM.md` in that repo.

**Prompt:**
```text
You are an expert Frontend Architect.
Analyze the provided repository codebase.
Identify the key files responsible for the UI structure, styling, and logic.

Output a concise summary in the following JSON-like format (Markdown):

# Repository Structure Analysis

## Key Components
*   **Header**: [Path to header file]
*   **Footer**: [Path to footer file]
*   **Navigation**: [Path to sidebar/nav file]
*   **Main Layout**: [Path to layout wrapper]
*   **Global Styles**: [Path to main.css/tailwind.css]

## Routing
*   **Router Config**: [Path to router.js/routes.tsx]

## State Management
*   (If applicable) [Path to store/context]

## Description
(Brief 2-line summary of the tech stack: e.g., "React 18 with Tailwind CSS and Vite.")
```

