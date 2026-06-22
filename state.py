from typing import TypedDict, List, Dict, Any, Optional
from pydantic import BaseModel

# ─────────────────────────────────────────
# INPUT SCHEMAS (what user provides)
# ─────────────────────────────────────────
class UserInput(BaseModel):
    destination: str
    travel_dates: str
    budget: float
    travelers: int
    interests: List[str]
    requirements: List[str]
    preferred_airlines: List[str] = []

# ─────────────────────────────────────────
# AGENT OUTPUT SCHEMAS (strict outputs)
# ─────────────────────────────────────────
class FlightOutput(BaseModel):
    airline: str
    departure: str
    return_date: str
    price_per_person: float
    total_flights: float

class HotelOutput(BaseModel):
    hotel: str
    area: str
    price_per_night: float
    nights: int
    total_cost: float
    rating: float
    family_friendly: bool

class AttractionsOutput(BaseModel):
    attractions: List[str]
    activity_cost_estimate: float

class WeatherOutput(BaseModel):
    temperature: str
    condition: str
    tips: List[str]

class VisaOutput(BaseModel):
    visa_required: bool
    processing_time: str
    documents: List[str]
    cost: str

class BudgetOutput(BaseModel):
    total_cost: float
    remaining_budget: float
    status: str
    flight_cost: float
    hotel_cost: float
    food_cost: float
    transport_cost: float
    activity_cost: float

class ItineraryOutput(BaseModel):
    itinerary: str
    final_plan: str

# ─────────────────────────────────────────
# LANGGRAPH STATE (each key written ONCE)
# ─────────────────────────────────────────
class TravelState(TypedDict):
    # User inputs (set once at start)
    destination: str
    travel_dates: str
    budget: float
    travelers: int
    interests: List[str]
    requirements: List[str]
    preferred_airlines: List[str]
    
    # Memory
    preferred_airlines_mem: List[str]
    food_preferences: List[str]
    budget_style: str
    
    # Agent outputs (each agent writes ONLY its own key)
    flight_info: FlightOutput
    hotel_info: HotelOutput
    attractions: AttractionsOutput
    weather_info: WeatherOutput
    visa_info: VisaOutput
    budget_result: BudgetOutput
    itinerary: ItineraryOutput
    
    # Status tracking
    current_step: str
    errors: List[str]