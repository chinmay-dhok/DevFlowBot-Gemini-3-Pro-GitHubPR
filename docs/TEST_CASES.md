# 🧪 CodeCrafter Agent: Test Matrix (V2 Beta)

## 1. Approval & Rejection Logic
| ID | Scenario | Trigger (Dev) | Expected Behavior | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-01** | **Direct Approval** | Reply `"APPROVE"` | 1. Agent detects command.<br>2. PR Created. <br>3. Status: `COMPLETED`. | ✅ Verified (V1) |
| **TC-02** | **Quoted Reply Approval** | Reply `"APPROVE"` (with quoted text). | 1. Agent strips quotes.<br>2. Detects `APPROVE`. | ✅ Fixed (V2) |
| **TC-03** | **Natural Language Approval** | Reply `"Sounds good"`, `"LGTM"`, `"Go ahead"`. | 1. **No Refinement Loop**.<br>2. Treated as Approval.<br>3. PR Created. | ✅ Fixed (Loop Fix) |

## 2. Refinement Loop
| ID | Scenario | Trigger (Dev) | Expected Behavior | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-04** | **Feedback Trigger** | Reply `"Change padding to 20px"`. | 1. Agent detects NO command.<br>2. Calls `RefinementAgent`. | ✅ Verified |
| **TC-05** | **File Targeting** | Feedback on a *Newly Created File*. | 1. Agent identifies the file created in Step 1.<br>2. Modifies THAT file (not default). | ✅ Fixed (Dynamic) |
| **TC-06** | **Detailed Plan** | Feedback loop runs. | 1. Email contains **"Refinement Strategy"** (Bullet points).<br>2. Email contains **HTML Diff**. | ✅ Implemented |
| **TC-07** | **Subject Hygiene** | Reply to "Refining: Fix...". | 1. Response Subject is `Refining: Fix...`.<br>2. **No** `Re: Refining: Re: Refining:` recursion. | ✅ Fixed |

## 3. Transparency & History
| ID | Scenario | Trigger | Expected Behavior | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-08** | **PR History** | Approve after Refinement. | PR Description contains `## 🔄 Developer Refinement History` with all feedback/actions. | ✅ Implemented |
| **TC-09** | **User Notification** | Ticket Completed. | User email contains `<h3>🔄 Developer Adjustments</h3>` list. | ✅ Implemented |

## 4. Edge Cases
| ID | Scenario | Trigger | Expected Behavior | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-10** | **Refinement Failure** | Feedback given for non-existent file. | Agent logs error but state returns to `WAITING_DEV_APPROVAL`. Email sent to Dev. | 🛡️ Handled |
| **TC-11** | **Security** | Prompt Injection in Feedback. | (Not explicitly filtered in V2 Beta Refiner yet). **Risk.** | ⚠️ V2 Limitation |
