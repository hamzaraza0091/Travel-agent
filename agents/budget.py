def budget_node(state):

    flight_total = state.get("flight_info", {}).get("total_flights", 0)

    hotel_total = state.get("hotel_info", {}).get("total_cost", 0)

    total_cost = flight_total + hotel_total

    budget = state.get("budget", 0)

    remaining = budget - total_cost

    return {
        "budget_result": {
            "total_cost": total_cost,
            "budget": budget,
            "remaining_budget": remaining,
            "status": "ok" if remaining >= 0 else "over_budget"
        }
    }