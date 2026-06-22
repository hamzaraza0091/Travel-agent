from langgraph.graph import StateGraph, START, END
from typing import TypedDict, List, Dict, Any


# ─────────────────────────────────────────
# STATE
# ─────────────────────────────────────────
class TravelState(TypedDict, total=False):
    # INPUT (READ ONLY AFTER START)
    destination: str
    travel_dates: str
    budget: float
    travelers: int
    interests: List[str]
    requirements: List[str]

    # MEMORY
    preferred_airlines_mem: List[str]
    food_preferences: List[str]
    budget_style: str

    # OUTPUTS (WRITTEN BY AGENTS)
    flight_info: Dict[str, Any]
    hotel_info: Dict[str, Any]
    attractions: Dict[str, Any]
    weather_info: Dict[str, Any]
    visa_info: Dict[str, Any]
    budget_result: Dict[str, Any]
    itinerary: Dict[str, Any]

    errors: List[str]


# ─────────────────────────────────────────
# IMPORT NODES
# ─────────────────────────────────────────
from agents.supervisor import supervisor_node
from agents.flights import flights_node
from agents.hotels import hotels_node
from agents.attractions import attractions_node
from agents.weather import weather_node
from agents.visa import visa_node
from agents.budget import budget_node
from agents.itinerary import itinerary_node


# ─────────────────────────────────────────
# SEQUENTIAL GRAPH (SAFE)
# ─────────────────────────────────────────
def build_graph():
    graph = StateGraph(TravelState)

    graph.add_node("supervisor", supervisor_node)
    graph.add_node("flights", flights_node)
    graph.add_node("hotels", hotels_node)
    graph.add_node("attractions", attractions_node)
    graph.add_node("weather", weather_node)
    graph.add_node("visa", visa_node)
    graph.add_node("budget", budget_node)
    graph.add_node("itinerary", itinerary_node)

    graph.add_edge(START, "supervisor")
    graph.add_edge("supervisor", "flights")
    graph.add_edge("flights", "hotels")
    graph.add_edge("hotels", "attractions")
    graph.add_edge("attractions", "weather")
    graph.add_edge("weather", "visa")
    graph.add_edge("visa", "budget")
    graph.add_edge("budget", "itinerary")
    graph.add_edge("itinerary", END)

    return graph.compile()


# ─────────────────────────────────────────
# PARALLEL GRAPH (SAFE FAN OUT / FAN IN)
# ─────────────────────────────────────────
def build_parallel_graph():
    graph = StateGraph(TravelState)

    graph.add_node("supervisor", supervisor_node)
    graph.add_node("flights", flights_node)
    graph.add_node("hotels", hotels_node)
    graph.add_node("attractions", attractions_node)
    graph.add_node("weather", weather_node)
    graph.add_node("visa", visa_node)
    graph.add_node("budget", budget_node)
    graph.add_node("itinerary", itinerary_node)

    graph.add_edge(START, "supervisor")

    # fan-out
    graph.add_edge("supervisor", "flights")
    graph.add_edge("supervisor", "hotels")
    graph.add_edge("supervisor", "attractions")
    graph.add_edge("supervisor", "weather")
    graph.add_edge("supervisor", "visa")

    # fan-in
    graph.add_edge("flights", "budget")
    graph.add_edge("hotels", "budget")
    graph.add_edge("attractions", "budget")
    graph.add_edge("weather", "budget")
    graph.add_edge("visa", "budget")

    graph.add_edge("budget", "itinerary")
    graph.add_edge("itinerary", END)

    return graph.compile()