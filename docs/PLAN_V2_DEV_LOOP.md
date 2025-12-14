# 🚀 Implementation Plan: CodeCrafter V2 (Developer Feedback Loop)

**Goal:** Evolve the agent from a "One-Shot" approver to a **"Co-Pilot"** that can iterate on code based on Developer feedback *before* merging.
**Model Upgrade:** Utilize **Gemini 1.5 Pro** (or "3.0" future equivalent) for deeper reasoning during refactoring.

---

## 1. The Problem (V1 Limitation)
Currently, `WAITING_DEV_APPROVAL` is binary:
*   `APPROVE` -> Merge.
*   `REJECT` -> Cancel.
*   `"Change X"` -> Ignored.

There is no room for *"Good start, but fix the indent"* or *"Use the new API instead"*.

## 2. Proposed Architecture (V2)

### A. State Machine Updates
New States allow for the loop:
1.  `WAITING_DEV_REVIEW` (Replaces `WAITING_DEV_APPROVAL`)
2.  `REFINEMENT_IN_PROGRESS` (Agent is fixing code based on feedback)

**The Loop:**
`WAITING_DEV_REVIEW` <--> `REFINEMENT_IN_PROGRESS`
(Until strictly `APPROVE` or `REJECT`)

### B. Logic Flow
1.  **Dev Reply**: "Please change the background to Blue."
2.  **Logic**:
    *   Agent detects **absence** of `APPROVE`/`REJECT`.
    *   Agent assumes **Feedback**.
    *   **Action**: Calls `Gemini Pro` with:
        *   Current Code / Diff
        *   Original Plan
        *   *Developer's Feedback Email*
3.  **Refinement**:
    *   Agent generates **New Patch**.
    *   Agent applies Patch.
    *   Agent runs QA (Self-Correction).
4.  **Re-Notify**:
    *   Agent sends **New Email** to Developer:
    *   *"Changes Updated. v2 Diff attached. Reply APPROVE to merge."*

---

## 3. Component Changes

### 1. `brain.py` (The "Pro" Brain)
*   New Method: `refine_code(original_code, current_diff, feedback_text)`
*   Model: Switch to `gemini-1.5-pro` (Higher reasoning capability) for this specific task to ensure context retention.

### 2. `main.py` (Event Loop)
*   **Update**: In `WAITING_DEV_REVIEW`, if command is NOT `APPROVE/REJECT`:
    *   Trigger `REFINEMENT_IN_PROGRESS`.
    *   Call `brain.refine_code`.
    *   Update State -> `WAITING_DEV_REVIEW` (Loop).

### 3. `dashboard.py`
*   Track "Iterations" (Revision Count 1, 2, 3...) to detect infinite loops.
*   **Circuit Breaker**: Auto-fail if > 5 iterations to prevent API cost spikes.

---

## 4. API & "Gemini 3 Pro"
*   **Context Window**: The feedback loop requires passing the *entire* conversation history (Original Request + Plan + Implementation + Feedback).
*   **Reasoning**: The model must understand *what* to keep and *what* to change.

## 5. Risk Assessment
*   **Infinite Loops**: Dev says "Fix A", Agent fixes A but breaks B. Dev says "Fix B", Agent breaks A.
    *   *Mitigation*: Circuit Breaker (Max 3 retries).
*   **Cost**: "Pro" models are more expensive.
    *   *Mitigation*: Use Flash for initial draft, Pro only for Refinement.

## 6. new Component: Context & Cache Agent (`context_agent.py`)
*   **Purpose**: A dedicated agent to manage the state and memory of the feedback loop.
*   **Responsibilities**:
    *   **Conversation History**: It retrieves the full history from `db.json` (User Request -> Plan -> V1 Code).
    *   **Context Caching**: It caches the *current state* of the repo (and the active diff) to avoid expensive re-scanning on every feedback turn.
    *   **Prompt Construction**: It assembles the "Big Context" prompt for the Gemini Pro model, ensuring "Feedback" is paired correctly with "Code V1".

