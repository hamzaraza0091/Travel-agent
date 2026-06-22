from memory.store import load_memory

def supervisor_node(state: dict) -> dict:
    """Supervisor: Extract and validate user inputs"""
    print("\n" + "="*50)
    print("🎯 SUPERVISOR AGENT")
    print("="*50)
    
    # Load memory for personalization
    mem = load_memory()
    
    # Set initial state values
    state["destination"] = state.get("destination", "").strip().title()
    state["travel_dates"] = state.get("travel_dates", "").strip()
    state["budget"] = float(state.get("budget", 0))
    state["travelers"] = int(state.get("travelers", 1))
    state["interests"] = [i.strip().lower() for i in state.get("interests", [])]
    state["requirements"] = state.get("requirements", [])
    
    # Memory values
    state["preferred_airlines_mem"] = mem.get("preferred_airlines", ["Emirates"])
    state["food_preferences"] = mem.get("food_preferences", [])
    state["budget_style"] = mem.get("budget_style", "budget")
    
    # Initialize errors list
    state["errors"] = []
    
    print(f"   📍 Destination: {state['destination']}")
    print(f"   💰 Budget: ${state['budget']}")
    print(f"   👥 Travelers: {state['travelers']}")
    print(f"   ⭐ Interests: {', '.join(state['interests'])}")
    
    return state