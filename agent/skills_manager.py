import os
import importlib.util
from typing import List, Callable, Dict, Any
import yaml
from agents import function_tool

class Skill:
    def __init__(self, name: str, description: str, instructions: str, tools: List[Callable]):
        self.name = name
        self.description = description
        self.instructions = instructions
        self.tools = tools

class SkillManager:
    def __init__(self, skills_dir: str):
        self.skills_dir = skills_dir
        self.skills: Dict[str, Skill] = {}

    def load_skills(self):
        """Dynamically loads all skills from the skills directory."""
        if not os.path.exists(self.skills_dir):
            return

        for skill_name in os.listdir(self.skills_dir):
            skill_path = os.path.join(self.skills_dir, skill_name)
            if os.path.isdir(skill_path):
                skill = self._load_single_skill(skill_path, skill_name)
                if skill:
                    self.skills[skill_name] = skill

    def _load_single_skill(self, path: str, name: str) -> Skill:
        skill_md_path = os.path.join(path, "SKILL.md")
        tools_path = os.path.join(path, "tools.py")

        if not os.path.exists(skill_md_path):
            return None

        # Parse SKILL.md for metadata and instructions
        with open(skill_md_path, "r", encoding="utf-8") as f:
            content = f.read()
            
        # Extract YAML frontmatter
        parts = content.split("---")
        metadata = {}
        instructions = content
        if len(parts) >= 3:
            metadata = yaml.safe_load(parts[1])
            instructions = parts[2].strip()

        # Load tools from tools.py if it exists
        tools = []
        if os.path.exists(tools_path):
            spec = importlib.util.spec_from_file_location(f"skills.{name}.tools", tools_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            
            # Find all functions defined in the module (exclude imports)
            for attr in dir(module):
                func = getattr(module, attr)
                # Check if it's callable and defined in this module (not imported)
                if callable(func) and not attr.startswith("__"):
                    func_module = getattr(func, "__module__", "")
                    if func_module == f"skills.{name}.tools":
                        # Dynamically apply the function_tool decorator
                        wrapped_tool = function_tool(func)
                        tools.append(wrapped_tool)

        return Skill(
            name=metadata.get("name", name),
            description=metadata.get("description", "No description provided"),
            instructions=instructions,
            tools=tools
        )

    def get_all_tools(self) -> List[Callable]:
        all_tools = []
        for skill in self.skills.values():
            all_tools.extend(skill.tools)
        return all_tools

    def get_combined_instructions(self) -> str:
        combined = "\n\n=== ADDITIONAL SKILLS ===\n"
        for skill in self.skills.values():
            combined += f"\nSkill: {skill.name}\nDescription: {skill.description}\nInstructions: {skill.instructions}\n"
        return combined
