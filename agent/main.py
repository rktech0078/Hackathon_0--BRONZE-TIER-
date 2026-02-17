import os
import sys
import asyncio
from datetime import datetime
from dotenv import load_dotenv
from openai import AsyncOpenAI
from agents import Agent, Runner, function_tool, OpenAIChatCompletionsModel, set_tracing_disabled
from rich.console import Console
from rich.panel import Panel
from skills_manager import SkillManager

# Initialize Console
console = Console()

# Disable tracing to avoid OpenAI API key warnings
set_tracing_disabled(True)

# Load environment variables
load_dotenv(".env.local") # Priority
load_dotenv(".env")       # Fallback

# Configuration
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = "https://openrouter.ai/api/v1"
MODEL_NAME = "openrouter/auto" 

if not OPENROUTER_API_KEY:
    console.print("[bold red]Error: OPENROUTER_API_KEY not found in .env or .env.local file.[/bold red]")
    sys.exit(1)

# Initialize OpenRouter Client
custom_client = AsyncOpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url=BASE_URL,
)

# Define Model Provider
model_provider = OpenAIChatCompletionsModel(
    model=MODEL_NAME,
    openai_client=custom_client
)

# --- Tools ---

@function_tool
async def read_file(path: str) -> str:
    """Reads the content of a file."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"

@function_tool
async def write_file(path: str, content: str) -> str:
    """Writes content to a file."""
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Successfully wrote to {path}"
    except Exception as e:
        return f"Error writing file: {str(e)}"

@function_tool
async def move_file(src: str, dest: str) -> str:
    """Moves a file from src to dest."""
    try:
        import shutil
        shutil.move(src, dest)
        return f"Successfully moved {src} to {dest}"
    except Exception as e:
        return f"Error moving file: {str(e)}"

@function_tool
async def update_dashboard(entry: str, insights: str = None) -> str:
    """Updates the structured Dashboard.md with a new activity entry and optional skill insights."""
    dashboard_path = "d:/AGENTIC_AI/Hackathon_0/AI EMPLOYEE OBSIDIAN/AI_Employee_Vault/Dashboard.md"
    try:
        if not os.path.exists(dashboard_path):
            return "Dashboard.md not found."
            
        with open(dashboard_path, "r", encoding="utf-8") as f:
            content = f.read()
            
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Replace or Append to Activity Log
        activity_line = f"- [x] {entry} ({timestamp})"
        if "{{ACTIVITY_LOG}}" in content:
            content = content.replace("{{ACTIVITY_LOG}}", activity_line + "\n{{ACTIVITY_LOG}}")
        else:
            # Fallback if placeholder is gone
            content += f"\n{activity_line}"
            
        # Update Metadata
        content = content.replace("{{LAST_HEARTBEAT}}", timestamp)
        content = content.replace("{{TIMESTAMP}}", timestamp)
        
        # Simplified Inbox Status check
        inbox_count = len(os.listdir("d:/AGENTIC_AI/Hackathon_0/AI EMPLOYEE OBSIDIAN/AI_Employee_Vault/Inbox"))
        status = "🔴 Pending Files" if inbox_count > 0 else "🟢 Clear"
        content = content.replace("{{INBOX_STATUS}}", status)

        # Update Skill Insights if provided
        if insights:
            content = content.replace("{{SKILL_INSIGHTS}}", insights)
        
        with open(dashboard_path, "w", encoding="utf-8") as f:
            f.write(content)
        return "Dashboard updated successfully."
    except Exception as e:
        return f"Error updating dashboard: {str(e)}"

# --- Skill Discovery ---
skills_dir = os.path.join(os.path.dirname(__file__), "..", "skills")
skill_manager = SkillManager(skills_dir)
skill_manager.load_skills()

# Combine system tools with skill-based tools
system_tools = [read_file, write_file, move_file, update_dashboard]
skill_tools = skill_manager.get_all_tools()
all_agent_tools = system_tools + skill_tools

# Combine instructions
base_instructions = """You are an AI employee. 
1. Read the detected file from the Inbox.
2. If it is a simple message, move it to 'Done'.
3. If it requires work, move it to 'Needs_Action'.
4. ALWAYS update the Dashboard with a concise summary of your action.
5. Use the update_dashboard tool for every processing step."""

skill_instructions = skill_manager.get_combined_instructions()
final_instructions = base_instructions + skill_instructions

# --- Agent Initialization ---

agent = Agent(
    name="Claude Code Clone",
    instructions=final_instructions,
    model=model_provider,
    tools=all_agent_tools,
)

async def main():
    if len(sys.argv) < 2:
        console.print("[bold yellow]Usage: python agent/main.py <instruction_or_file_path>[/bold yellow]")
        return

    instruction = sys.argv[1]
    
    # Check if instruction is a path
    if os.path.exists(instruction):
        file_path = instruction
        user_prompt = f"New file in Inbox: {file_path}. Process it."
    else:
        user_prompt = instruction

    try:
        result = await Runner.run(agent, user_prompt)
        if result.final_output:
            console.print(f"[bold green]Agent Response:[/bold green] {result.final_output}")
        else:
            console.print("[dim]Agent execution completed with no direct output.[/dim]")
    except Exception as e:
        console.print(f"[bold red]Error during agent execution:[/bold red] {e}")

if __name__ == "__main__":
    asyncio.run(main())
