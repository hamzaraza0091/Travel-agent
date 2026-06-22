def itinerary_node(state):

    destination = state["destination"]

    itinerary_text = f"""
DAY 1
Arrival in {destination}
Check into hotel

DAY 2
Visit Burj Khalifa
Explore Dubai Mall

DAY 3
Jumeirah Beach
Dubai Marina

DAY 4
Shopping and Food Tour

DAY 5
Free Day

DAY 6
Return Flight
"""

    return {
        "itinerary": {
            "itinerary": itinerary_text
        }
    }