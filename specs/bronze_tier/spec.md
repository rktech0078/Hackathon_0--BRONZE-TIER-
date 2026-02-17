# Bronze Tier Specification

## 1. Goal
Create a "Minimum Viable Deliverable" for Hackathon 0 Bronze Tier, consisting of a file-system based AI workflow with a custom AI agent and a watcher script.

## 2. Deliverables
1.  **Obsidian Vault (`AI_Employee_Vault`)**:
    -   Location: `d:/AGENTIC_AI/Hackathon_0/AI EMPLOYEE OBSIDIAN/AI_Employee_Vault`
    -   Structure:
        -   `Dashboard.md`
        -   `Company_Handbook.md`
        -   Directories: `/Inbox`, `/Needs_Action`, `/Done`
2.  **Custom AI Agent**:
    -   Simulates "Claude Code" behavior using `OPENAI_AGENTS_SDK_PYTHON`.
    -   Uses OpenRouter API (User provided key).
    -   Capabilities:
        -   Read/Write files in the Vault.
        -   Process items in `/Inbox` and move them to `/Needs_Action` or `/Done`.
        -   Update `Dashboard.md`.
3.  **Watcher Script**:
    -   Monitors `/Inbox` for new files.
    -   Triggers the AI Agent when a new file is detected.

## 3. Technology Stack
-   **Language**: Python (managed by `uv`).
-   **AI SDK**: `openai-agents-python` (v0.7.0+).
-   **Model Provider**: OpenRouter (via OpenAI client compatibility).
-   **File System**: Standard Python `os`/`shutil` or `pathlib`.

## 4. User Interaction
-   User communicates via terminal.
-   Watcher runs in background (or separate terminal).
-   Agent logs activities to console.

## 5. Constraints
-   "Ask user to run commands" - no auto-execution of shell commands without confirmation.
-   Use `context7` for docs (Completed).
