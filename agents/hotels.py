def hotels_node(state):
    nights = 5
    price_per_night = 120

    total_cost = nights * price_per_night

    return {
        "hotel_info": {
            "hotel": "Pearl Continental",
            "area": "Downtown",
            "rating": 4.5,
            "price_per_night": price_per_night,
            "nights": nights,
            "total_cost": total_cost
        }
    }