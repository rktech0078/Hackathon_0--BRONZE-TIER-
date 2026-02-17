import os
import sys
import asyncio

# Add the agent directory to path so we can import skills_manager
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "agent"))
from skills_manager import SkillManager

async def test_skills():
    print("--- Testing Skill Discovery ---")
    skills_dir = os.path.join(os.path.dirname(__file__), "..", "skills")
    manager = SkillManager(skills_dir)
    manager.load_skills()
    
    print(f"Discovered Skills: {list(manager.skills.keys())}")
    
    for name, skill in manager.skills.items():
        print(f"\nSkill: {skill.name}")
        print(f"Description: {skill.description}")
        print(f"Tools: {[getattr(t, 'name', t.__name__) for t in skill.tools]}")
        
    print("\n--- Testing Tool Execution ---")
    if "vault_analytics" in manager.skills:
        # Find the analyze_vault_trends tool
        tools = manager.skills["vault_analytics"].tools
        analyze_tool = next((t for t in tools if t.__name__ == "analyze_vault_trends"), None)
        
        if analyze_tool:
            print(f"Executing {analyze_tool.name}...")
            result = await analyze_tool.func()  # Execute the underlying function
            print(f"Result: {result}")
        else:
            print("Error: analyze_vault_trends tool not found.")

if __name__ == "__main__":
    asyncio.run(test_skills())
