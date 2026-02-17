import sys
import time
import subprocess
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.live import Live
from datetime import datetime

console = Console()

class NewFileHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            timestamp = datetime.now().strftime("%H:%M:%S")
            console.print(f"[bold blue][{timestamp}][/bold blue] 📂 [cyan]New file detected:[/cyan] [yellow]{event.src_path}[/yellow]")
            
            # Trigger the agent
            # We use the python executable from the current environment
            python_exe = sys.executable 
            agent_script = os.path.join(os.path.dirname(os.path.dirname(__file__)), "agent", "main.py")
            
            with console.status("[bold green]Agent is processing...[/bold green]"):
                try:
                    result = subprocess.run([python_exe, agent_script, event.src_path], capture_output=True, text=True, check=True)
                    console.print(Panel(result.stdout, title="[bold green]Agent Output[/bold green]", border_style="green"))
                except subprocess.CalledProcessError as e:
                    console.print(Panel(e.stderr, title="[bold red]Agent Error[/bold red]", border_style="red"))

def main():
    banner = """
    [bold magenta]
     █████╗ ██╗    ███████╗███╗   ███╗██████╗ ██╗      ██████╗ ██╗   ██╗███████╗███████╗
    ██╔══██╗██║    ██╔════╝████╗ ████║██╔══██╗██║     ██╔═══██╗╚██╗ ██╔╝██╔════╝██╔════╝
    ███████║██║    █████╗  ██╔████╔██║██████╔╝██║     ██║   ██║ ╚████╔╝ █████╗  █████╗  
    ██╔══██║██║    ██╔══╝  ██║╚██╔╝██║██╔═══╝ ██║     ██║   ██║  ╚██╔╝  ██╔══╝  ██╔══╝  
    ██║  ██║██║    ███████╗██║ ╚═╝ ██║██║     ███████╗╚██████╔╝   ██║   ███████╗███████╗
    ╚═╝  ╚═╝╚═╝    ╚══════╝╚═╝     ╚═╝╚═╝     ╚══════╝ ╚═════╝    ╚═╝   ╚══════╝╚══════╝
    [/bold magenta]
    [cyan]Modern File Watcher & AI Agent System[/cyan]
    """
    console.print(banner)
    
    path = "d:/AGENTIC_AI/Hackathon_0/AI EMPLOYEE OBSIDIAN/AI_Employee_Vault/Inbox"
    
    # Ensure Inbox exists
    if not os.path.exists(path):
        os.makedirs(path)
        console.print(f"[yellow]Created Inbox directory at: {path}[/yellow]")

    event_handler = NewFileHandler()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=False)
    observer.start()
    
    console.print(Panel(f"Monitoring [bold cyan]{path}[/bold cyan] for new files...", title="[bold green]System Active[/bold green]"))
    console.print("[dim]Press Ctrl+C to stop.[/dim]\n")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == "__main__":
    main()
