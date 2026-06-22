def flights_node(state):
    travelers = state.get("travelers", 1)

    price_per_person = 450
    total_flights = price_per_person * travelers

    return {
        "flight_info": {
            "airline": "PIA",
            "departure": "Islamabad",
            "return_date": state["travel_dates"],
            "price_per_person": price_per_person,
            "total_flights": total_flights
        }
    }