# AI Employee System (Hackathon-0)

[![Python Version](https://img.shields.io/badge/python-3.13+-blue.svg)](https://www.python.org/downloads/)
[![Spec-Driven Development](https://img.shields.io/badge/Methodology-SDD-orange.svg)](GEMINI.md)
[![Powered by OpenAI Agents](https://img.shields.io/badge/Powered%20By-OpenAI%20Agents-green.svg)](https://github.com/openai/openai-agents)

An enterprise-grade, extensible AI agent system designed to automate workflow management through a specialized "AI Employee" architecture. It integrates seamlessly with Obsidian for dashboarding and uses Spec-Driven Development (SDD) principles for robust and maintainable growth.

## 🚀 Overview

The **AI Employee System** is more than just a chatbot; it's a background agent that monitors your workspace (Obsidian), processes incoming tasks, and provides real-time insights. By leveraging a dynamic skill-loading system, the agent can be extended with new capabilities without altering its core logic.

### Key Mission
To bridge the gap between human-readable notes and automated task execution, providing a persistent digital workforce that lives within your personal knowledge management system.

## 🌟 Enterprise Features

-   **Dynamic Skill Discovery:** Automatically detects and loads new capabilities from the `skills/` directory at runtime.
-   **Automated Workspace Monitoring:** Real-time file system watching via `watchdog` to trigger agent actions immediately upon new input.
-   **Structured Governance:** Adheres to Spec-Driven Development (SDD) with automated Prompt History Records (PHR) and Architectural Decision Records (ADR).
-   **Obsidian Integration:** Uses Obsidian as a "Headless UI" for task management and status reporting.
-   **Extensible Tooling:** Easy-to-add Python-based tools for each skill.
-   **Rich Terminal Interface:** High-visibility logging and status reporting using the `rich` library.

## 🏗 System Architecture

```mermaid
graph TD
    A[Obsidian Inbox] -->|New File| B(File Watcher)
    B -->|Trigger| C[AI Agent Core]
    C -->|Discover| D{Skill Manager}
    D -->|Load| E[Skill: Vault Analytics]
    D -->|Load| F[Skill: Custom Skills...]
    C -->|Execute| G[OpenRouter / LLM]
    G -->|Result| C
    C -->|Update| H[Obsidian Dashboard]
    C -->|Move| I[Obsidian Done/Action]
```

1.  **Watcher (`scripts/watcher.py`):** Monitors the Obsidian `Inbox` for new Markdown files.
2.  **Agent Core (`agent/main.py`):** The central brain powered by `openai-agents`.
3.  **Skill Manager (`agent/skills_manager.py`):** Dynamically injects instructions and tools from the `skills/` subdirectories.
4.  **Tools:** System-level tools (file I/O, dashboard updates) and skill-specific tools.

## 🛠 Tech Stack

-   **Language:** Python 3.13+
-   **Agent Framework:** `openai-agents` (Async implementation)
-   **LLM Provider:** OpenRouter (supporting `openrouter/auto`)
-   **CLI/UI:** `rich` for beautiful terminal output.
-   **Automation:** `watchdog` for file system events.
-   **Package Management:** `uv` for lightning-fast dependency resolution.

## 📥 Installation

### Prerequisites
-   [uv](https://github.com/astral-sh/uv) installed.
-   An OpenRouter API Key.
-   Obsidian (optional, for the vault integration).

### Setup
1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd hackathon-0
    ```

2.  **Install dependencies:**
    ```bash
    uv sync
    ```

3.  **Configure Environment:**
    Copy `.env.example` to `.env` and add your OpenRouter API key.
    ```bash
    cp .env.example .env
    # Edit .env and set OPENROUTER_API_KEY
    ```

4.  **Configure Paths:**
    Currently, paths to the Obsidian vault are hardcoded in `agent/main.py` and `scripts/watcher.py`. Update these variables to point to your local vault.

## 📖 Usage Guide

### Starting the Watcher
To run the system in "Auto-Pilot" mode, start the watcher script:
```bash
uv run scripts/watcher.py
```
This will monitor the `Inbox` folder. Any file dropped there will be processed by the AI Employee.

### Manual Execution
You can also trigger the agent manually with a specific instruction:
```bash
uv run agent/main.py "Analyze the latest project notes in the vault."
```

## 🧩 Skill Development

Adding a new skill is as simple as creating a new folder in the `skills/` directory.

### Skill Structure
```text
skills/
└── my_new_skill/
    ├── SKILL.md   # YAML metadata + instructions
    └── tools.py   # Python functions (automatic tool conversion)
```

1.  **`SKILL.md`**: Define the name, description, and specific instructions for the agent when using this skill.
2.  **`tools.py`**: Define async Python functions. The system will automatically wrap them as agent tools.

## 🗃 Obsidian Integration

The system expects an Obsidian vault with the following structure:
-   `Inbox/`: Where you drop new tasks/notes for the agent.
-   `Done/`: Where the agent moves processed files.
-   `Needs_Action/`: Where the agent moves files requiring human attention.
-   `Dashboard.md`: A central file the agent updates with its heartbeat and activity log.

## 🛡 Governance & SDD

This project follows **Spec-Driven Development**.
-   **Specs:** Found in `specs/`. Every feature starts with a `spec.md`.
-   **PHR:** Prompt History Records are maintained in `history/prompts/` to track LLM interactions.
-   **ADR:** Architectural Decision Records in `history/adr/` document key system design choices.

Refer to [GEMINI.md](GEMINI.md) for detailed agent guidelines.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
