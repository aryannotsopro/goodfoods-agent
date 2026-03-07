from pydantic import BaseModel, Field
from typing import List, Optional

class Review(BaseModel):
    author: str
    rating: float = Field(ge=1, le=5)
    text: str

class AvailableTables(BaseModel):
    two_seater: int = Field(default=0, alias="2-seater")
    four_seater: int = Field(default=0, alias="4-seater")
    six_seater: int = Field(default=0, alias="6-seater")
    eight_seater: int = Field(default=0, alias="8-seater")
    
    class Config:
        populate_by_name = True

class DietaryOptions(BaseModel):
    vegetarian: bool = False
    vegan: bool = False
    gluten_free: bool = False
    halal: bool = False

class Amenities(BaseModel):
    parking: bool = False
    wifi: bool = False
    outdoor_seating: bool = False
    live_music: bool = False

class RestaurantBase(BaseModel):
    name: str
    description: str
    address: str
    cuisine_type: str
    price_range: str # e.g., "$", "$$", "$$$", "$$$$"
    rating: float = Field(default=0.0, ge=0, le=5)
    operating_hours: str # e.g., "11:00 AM - 10:00 PM"
    available_tables: AvailableTables
    dietary_options: DietaryOptions
    amenities: Amenities
    image_url: Optional[str] = None
    reviews: List[Review] = Field(default_factory=list)
    peak_hour_pricing: bool = False

class Restaurant(RestaurantBase):
    id: str

class RestaurantSearchFilter(BaseModel):
    cuisine: Optional[str] = None
    location: Optional[str] = None
    price_range: Optional[str] = None
    rating_min: Optional[float] = None
    dietary_options: Optional[List[str]] = None
