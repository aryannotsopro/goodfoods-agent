from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from enum import Enum

class BookingStatus(str, Enum):
    CONFIRMED = "confirmed"
    MODIFIED = "modified"
    CANCELLED = "cancelled"
    COMPLETED = "completed"

class BookingBase(BaseModel):
    restaurant_id: str
    customer_name: str
    customer_email: EmailStr
    customer_phone: str
    date: str # ISO format YYYY-MM-DD
    time: str # HH:MM format
    party_size: int = Field(gt=0)
    special_requests: Optional[str] = None

class BookingCreate(BookingBase):
    pass

class Booking(BookingBase):
    id: str
    status: BookingStatus = BookingStatus.CONFIRMED
    cancellation_reason: Optional[str] = None

class BookingUpdate(BaseModel):
    date: Optional[str] = None
    time: Optional[str] = None
    party_size: Optional[int] = None
