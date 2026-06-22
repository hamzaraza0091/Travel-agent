from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class FlightInfo(BaseModel):
    airline: str
    departure: str
    return_date: str = Field(alias="return")
    price: float
    notes: Optional[str] = None

class HotelInfo(BaseModel):
    hotel: str
    price_per_night: float
    total_cost: float
    area: Optional[str] = None
    family_friendly: bool = True
    rating: Optional[float] = None

class WeatherInfo(BaseModel):
    temperature: str
    condition: str
    tips: Optional[List[str]] = None

class VisaInfo(BaseModel):
    visa_required: bool
    processing_time: str
    documents: List[str]
    notes: Optional[str] = None

class BudgetResult(BaseModel):
    total_cost: float
    remaining_budget: float
    status: str  # "ok" or "over_budget"
    suggestions: Optional[List[str]] = None