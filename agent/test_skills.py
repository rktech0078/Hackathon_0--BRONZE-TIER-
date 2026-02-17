import os
import sys
import asyncio

# Add the root and agent directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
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
        print(f"Tools: {[getattr(t, 'name', 'unknown') for t in skill.tools]}")
        
    print("\n--- Testing Tool Execution ---")
    try:
        from skills.vault_analytics.tools import analyze_vault_trends
        print("Executing analyze_vault_trends (direct import)...")
        result = await analyze_vault_trends()
        print(f"Result: {result}")
    except ImportError:
        print("Error: Could not import vault_analytics tools for testing.")

if __name__ == "__main__":
    asyncio.run(test_skills())
