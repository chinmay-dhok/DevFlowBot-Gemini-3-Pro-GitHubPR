# 🎤 Hackathon Presentation & Visual Assets Prompts

Use these prompts with Gemini Advanced, ChatGPT Plus, or Image Generation tools to create your Hackathon materials.

---

## 1. 📊 Presentation Slides Prompt The Agentic Hackathon
**Goal**: Create a compelling "Pitch Deck" structure for DevFlowBot-Gemini-3-Pro-GitHubPR Agent.
**Tool**: Copy/Paste this into Gemini Advanced or ChatGPT.

**Prompt:**
> You are a Pitch Deck Expert for a Hackathon Team.
> We have built **"DevFlowBot-Gemini-3-Pro-GitHubPR Agent V1.1 (Smart Edition)"**.
> 
> **Project Description**:
> An autonomous "Junior Frontend Developer" agent that fixes UI bugs and implements features.
> It uses **Google Gemini 3.0 Pro** to understand intent, generate code, and self-correct.
> Unlike valid "auto-coders", it features a **"Context-Aware Refinement Loop"**: if a human says "Make it blue", the agent remembers *what* it was working on and refines it, rather than starting over.
> It also has a **"Security Sentinel"** (Gemini Shield) that blocks malicious requests (like "Delete database").
> 
> **Key Features**:
> 1.  **Smart Intent Classification**: Distinguishes between "Approve" (Merge), "Refine" (Fix), and "Reject" (Block).
> 2.  **Continuous Repo Sync**: Always pulls the latest main branch before starting new work.
> 3.  **Human-in-the-Loop**: Zero-trust. Nothing is committed without email approval.
> 
> **Task**:
> Generate a 7-slide structure for a 3-minute Hackathon Demo pitch.
> For each slide, provide:
> *   **Title** (Catchy)
> *   **Key Talking Points** (Bulleted, punchy)
> *   **Visual Idea** (What should be on the screen?)
> 
> **Structure Requirements**:
> *   Slide 1: Title & Tagline (The Hook)
> *   Slide 2: The Problem (Vague AI, Hallucinations, Lack of Context)
> *   Slide 3: Our Solution (The "Smart" Architect - Gemini 3.0 Pro)
> *   Slide 4: Under the Hood (Architecture & Security Sentinel)
> *   Slide 5: The "Refinement Logic" (The Killer Feature)
> *   Slide 6: Tech Stack (Python, Gemini API, GitHub, IMAP)
> *   Slide 7: Future Roadmap (Phase 2) & Call to Action
>     *   **Cloud Scale**: Deploying to **GCP Compute Engine** for 24/7 autonomous availability.
>     *   **Enterprise Rollout**: Org-level implementation with SSO, RBAC, and Audit Logging.
>     *   **Omnichannel**: Moving beyond Email to **OTS Ticketing Tool System** integration.
>     *   **Codebase RAG**: Indexing the entire organization's code for deep context awareness.
>     *   **Call to Action**: "Merge the PR and let DevFlowBot-Gemini-3-Pro-GitHubPR start fixing bugs today!"

---

## 2. 🎨 Visual Architecture Diagram Prompt
**Goal**: Generate a futuristic, high-fidelity diagram for the slides.
**Tool**: Copy/Paste this into Midjourney, DALL-E 3, or Gemini Image Gen.

**Prompt:**
> A futuristic, 3D isometric system architecture diagram for an AI Coding Agent named "DevFlowBot-Gemini-3-Pro-GitHubPR".
> 
> **Central Node**: A glowing, holographic brain labeled "**Gemini 3.0 Pro Brain**" (Pulsing with blue/violet light).
> 
> **Left Input**: An envelope icon (Email) flying into a shield labeled "**Security Sentinel**" (Gold Shield). The shield is filtering out red "Malicious" data and passing green "Clean" data to the Brain.
> 
> **Right Output**: A GitHub "Octocat" logo sitting on a pile of code blocks, representing the "**Pull Request**".
> 
> **Bottom Loop**: A circular arrow connecting the "Developer" (Human silhouette) back to the "Brain". Label this arrow "**Refinement Loop**".
> 
> **Style**: Cyberpunk meets Clean SaaS. Dark background (#0f172a), Neon Blue (#3b82f6) and Emerald Green (#10b981) accents. Glassmorphism effects on the nodes. High resolution, 4k, unreal engine render style.

---

## 3. 🧩 Tech-Accurate Diagram (Mermaid)
**Goal**: A precise flow for technical judges.
**Tool**: Copy/Paste into a Markdown viewer or Mermaid Live Editor.

```mermaid
graph LR
    %% Styles
    classDef brain fill:#4f46e5,stroke:#fff,stroke-width:4px,color:white;
    classDef shield fill:#f59e0b,stroke:#fff,stroke-width:2px,color:white;
    classDef human fill:#10b981,stroke:#fff,stroke-width:2px,color:white;
    classDef git fill:#1f2937,stroke:#fff,stroke-width:2px,color:white;

    User(📧 Email Request) --> Sentinel{🛡️ Security Sentinel<br/>Gemini Flash}
    Sentinel -- Blocked --> Reject(❌ Stop)
    Sentinel -- Safe --> Planner(🧠 Brain: Planning<br/>Gemini 3.0 Pro)
    
    Planner --> HumanREVIEW[👤 User Approval]
    HumanREVIEW --> Coder(⚙️ Execution Engine)
    
    Coder --> QA(🕵️ QA Review<br/>Self-Correction)
    QA --> DevREVIEW[👨‍💻 Developer Review]
    
    DevREVIEW -- "Make changes" --> Refine{🔄 Refinement Loop<br/>Context Injection}
    Refine --> Coder
    
    DevREVIEW -- "Approve" --> PR(🐙 GitHub PR)
    
    class Planner,Coder,Refine brain;
    class Sentinel shield;
    class HumanREVIEW,DevREVIEW human;
    class PR git;
```
