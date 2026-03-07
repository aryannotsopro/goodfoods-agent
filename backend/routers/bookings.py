from fastapi import APIRouter, HTTPException, Query
from typing import Dict
from ..models.booking import Booking, BookingCreate, BookingUpdate
from ..services.booking_service import BookingService

router = APIRouter(prefix="/api", tags=["bookings"])
service = BookingService()

@router.get("/availability", response_model=Dict[str, bool])
def check_availability(
    restaurant_id: str,
    date: str,
    time: str,
    party_size: int = Query(..., gt=0)
):
    try:
        is_avail = service.check_availability(restaurant_id, date, time, party_size)
        return {"available": is_avail}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/bookings", response_model=Booking)
def create_booking(booking_in: BookingCreate):
    try:
        return service.create_booking(booking_in)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/bookings/{booking_id}", response_model=Booking)
def get_booking(booking_id: str):
    b = service.get_booking(booking_id)
    if not b:
        raise HTTPException(status_code=404, detail="Booking not found")
    return b

@router.put("/bookings/{booking_id}", response_model=Booking)
def modify_booking(booking_id: str, update_data: BookingUpdate):
    try:
        return service.modify_booking(booking_id, update_data)
    except ValueError as e:
        if "not found" in str(e).lower():
            raise HTTPException(status_code=404, detail=str(e))
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/bookings/{booking_id}", response_model=Booking)
def cancel_booking(booking_id: str, reason: str = Query(...)):
    try:
        return service.cancel_booking(booking_id, reason)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
