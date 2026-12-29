# DevFlowBot-Gemini-3-Pro-GitHubPR (V1.1) 🤖

**CodeCrafter** is an autonomous AI agent designed to automate frontend development workflows. It listens to email requests, analyzes requirements, generates code, runs QA checks, and opens Pull Requests (PRs) on GitHub—all while keeping the human developer in the loop for approvals and refinements.
> **New in V1.1**: Smart Intent Classification (LLM-based) and Context-Aware Refinement Loops.

## 🌟 Key Features

*   **Email-Driven Workflow**: Initiates tasks via email (Subject: "Fix Header", Body: "Make it sticky").
*   **Repo-Agnostic**: Works with any GitHub repository provided in the configuration.
*   **Smart Intent Classification 🧠**: Uses LLM to distinguish between "Approve", "Reject", and "Refinement" (conversational feedback).
*   **Security First**:
    *   **Sentinel Agent**: Scans incoming requests for secrets (API keys) and scope creep.
    *   **Allowlist**: Only processes emails from authorized users/developers.
*   **Human-in-the-Loop**:
    *   **Approval Gate**: Agents pause for Developer "APPROVE" or "REJECT".
    *   **Refinement**: Developers can reply with feedback (e.g., "Change color to blue"), and the agent iterates.
*   **Token Tracking**: Logs API token usage per ticket for cost management.
*   **Dashboard**: Local JSON-based dashboard to track ticket status.

## 📂 Repository Structure

```text
├── agent_roles/          # Persona definitions (System Prompts)
├── docs/                 # Documentation & Architecture guides
├── repo_clone/           # (Auto-generated) Local clone of the target repo
├── .env                  # Configuration & Secrets (Not committed)
├── brain.py              # AI Core: Interfaces with Google Gemini (LLM)
├── dashboard.py          # Dashboard Logger (JSON)
├── email_ops.py          # Outlook/IMAP/SMTP Email Client
├── main.py               # Main Event Loop & State Machine
├── refinement_agent.py   # Specialist Agent for iterative code fixes
├── state.py              # JSON Database Manager (db.json)
├── tools.py              # Git & File System Tools
└── requirements.txt      # Python Dependencies
```

## 🚀 Getting Started

### Prerequisites

*   Python 3.10+
*   Google Cloud Project with Vertex AI / Gemini API enabled.
*   Gmail Account (with App Password).
*   GitHub Account (with PAT).

### Installation

1.  **Clone the Agent**
    ```bash
    git clone https://github.com/chinmay-dhok/DevFlowBot-Gemini-3-Pro-GitHubPR.git
    cd DevFlowBot-Gemini-3-Pro-GitHubPR
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configuration (.env)**
    Create a `.env` file in the root directory:
    ```ini
    # AI Provider
    GOOGLE_API_KEY=your_gemini_api_key_here
    GOOGLE_CLOUD_PROJECT=your_gcp_project_id
    GCP_LOCATION=us-central1

    # Email Settings (The Agent)
    AGENT_EMAIL=your_agent_email@gmail.com
    AGENT_PASS=your_app_password
    IMAP_SERVER=imap.gmail.com
    SMTP_SERVER=smtp.gmail.com

    # Access Control
    AUTHORIZED_DEV_EMAIL=approved_approver@example.com
    AUTHORIZED_USER_EMAIL=approved_requestor@example.com

    # GitHub Target
    REPO_URL=https://github.com/username/target-repo.git
    GITHUB_TOKEN=ghp_your_personal_access_token
    ```

## 🏃‍♂️ Usage

1.  **Start the Agent**
    ```bash
    python main.py
    ```
    The agent will pull the latest changes from the target repo and start polling for emails.

2.  **Send a Request**
    *   **To**: `AGENT_EMAIL`
    *   **Subject**: `Feature: Add Dark Mode Toggle`
    *   **Body**: `Please add a button in the header to switch themes.`

3.  **Review Process**
    *   The Agent analyzes, generates code, and sends a **Review Request** email to the `AUTHORIZED_DEV_EMAIL`.
    *   **To Approve**: Reply `APPROVE`. The agent opens a PR.
    *   **To Refine**: Reply with instructions (e.g., `Make the button round`). The agent refines and resubmits.
    *   **To Reject**: Reply `REJECT`.

4.  **Monitoring**
    *   Check `dashboard_log.json` for live status and token usage.
    *   Check `db.json` for internal state.

## 🛠️ Troubleshooting

*   **"Unauthorized Sender"**: Ensure your email is listed in `AUTHORIZED_USER_EMAIL` in `.env`.
*   **"Socket/SSL Error"**: Check your internet connection or Gmail IMAP settings.
*   **"Stuck in Loop"**: Delete `db.json` and `dashboard_log.json` to reset the agent's memory.

## 📄 License

MIT License.


## 👤 Author
**Chinmay Dhok**

License: MIT