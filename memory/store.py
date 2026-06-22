import json
from pathlib import Path

MEM_PATH = Path("memory/user_memory.json")

def load_memory() -> dict:
    """Load user preferences from disk"""
    if MEM_PATH.exists():
        try:
            return json.loads(MEM_PATH.read_text())
        except:
            pass
    return {
        "preferred_airlines": [],
        "favorite_destinations": [],
        "budget_style": "budget",
        "food_preferences": [],
        "travel_history": []
    }

def save_memory(mem: dict) -> None:
    """Save user preferences to disk"""
    MEM_PATH.parent.mkdir(parents=True, exist_ok=True)
    MEM_PATH.write_text(json.dumps(mem, indent=2))

def update_memory(destination: str, interests: list, budget: float) -> None:
    """Update memory after planning a trip"""
    mem = load_memory()
    
    if destination not in mem["favorite_destinations"]:
        mem["favorite_destinations"].append(destination)
    
    mem["travel_history"].append({
        "destination": destination,
        "interests": interests,
        "budget": budget
    })
    
    save_memory(mem)