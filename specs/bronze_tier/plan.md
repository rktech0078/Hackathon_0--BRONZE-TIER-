# Bronze Tier Implementation Plan

# Goal
Implement a Minimum Viable Product (MVP) for the Hackathon Bronze Tier, featuring a custom AI agent (simulating Claude Code) and a file system watcher.

## Proposed Changes

### 1. Project Initialization
-   [x] Create `specs/bronze_tier/` directory.
-   [x] Initialize Python project using `uv`.
-   [ ] Install dependencies: `openai-agents` (Note: PyPI name is `openai-agents`), `watchdog`, `python-dotenv`.

### 2. File Structure (The Vault)
-   [x] Create Directory: `d:/AGENTIC_AI/Hackathon_0/AI EMPLOYEE OBSIDIAN/AI_Employee_Vault`
-   [x] Create Subdirectories in *NEW* Location: `d:\AGENTIC_AI\Hackathon_0\AI EMPLOYEE OBSIDIAN\AI_Employee_Vault` -> `/Inbox`, `/Needs_Action`, `/Done`
-   [ ] Create Files in *NEW* Location: `Dashboard.md`, `Company_Handbook.md`.
-   [ ] **Cleanup**: Delete the incorrectly created `d:/AGENTIC_AI/Hackathon_0/AI_Employee_Vault`.

### 3. AI Agent Implementation (`agent/`)
-   [ ] **Create `agent/main.py`**:
    -   Initialize `OpenAIProvider` with `base_url="https://openrouter.ai/api/v1"` and User's API Key.
    -   Define `Agent` with tools/skills:
        -   `read_file(path)`
        -   `write_file(path, content)`
        -   `move_file(src, dest)`
        -   `update_dashboard(entry)`
    -   Main loop: Process command line arguments or interactive input.

### 4. Watcher Script (`scripts/`)
-   [ ] **Create `scripts/watcher.py`**:
    -   Use `watchdog` library to monitor `AI_Employee_Vault/Inbox`.
    -   On `FileCreated` event:
        -   Log event.
        -   Trigger `agent/main.py` with the file path as context.

### 5. Integration
-   [ ] Create `run.bat` or `run.ps1` to start the watcher and agent.

## Verification Plan

### Automated Tests
-   None (Hackathon MVP).

### Manual Verification
1.  **Environment Setup**:
    -   Run `uv init` and `uv pip install ...`.
    -   Set `OPENROUTER_API_KEY` in `.env`.
2.  **Vault Check**:
    -   Verify folders and files exist in `AI_Employee_Vault`.
3.  **Agent Logic**:
    -   Run `python agent/main.py --instruction "Hello World"`.
    -   Verify it responds using OpenRouter.
4.  **Watcher Test**:
    -   Start `python scripts/watcher.py`.
    -   Drop a file into `AI_Employee_Vault/Inbox`.
    -   Verify Agent picks it up and processes it (e.g., moves to `/Needs_Action`).

## User Review Required
-   **API Key**: User must provide OpenRouter API Key in `.env`.
-   **Execution**: User must run the start commands manually.
