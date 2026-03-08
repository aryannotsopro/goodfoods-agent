import json
import os
import uuid
from datetime import datetime
from typing import List, Optional
from ..models.booking import Booking, BookingCreate, BookingUpdate, BookingStatus
from .restaurant_service import RestaurantService

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
BOOKINGS_FILE = os.path.join(DATA_DIR, "bookings.json")

class BookingService:
    def __init__(self):
        self.restaurant_service = RestaurantService()
        self._bookings = self._load_data()

    def _load_data(self) -> List[Booking]:
        if not os.path.exists(BOOKINGS_FILE):
            return []
        with open(BOOKINGS_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return [Booking(**b) for b in data]

    def _save_data(self):
        try:
            with open(BOOKINGS_FILE, 'w', encoding='utf-8') as f:
                json.dump([b.model_dump(mode='json') for b in self._bookings], f, indent=4)
        except OSError as e:
            print(f"Skipping disk write (Serverless Read-Only Environment): {e}")

    def _get_table_capacity(self, party_size: int) -> str:
        if party_size <= 2: return "2-seater"
        elif party_size <= 4: return "4-seater"
        elif party_size <= 6: return "6-seater"
        else: return "8-seater"

    def check_availability(self, restaurant_id: str, target_date: str, target_time: str, party_size: int) -> bool:
        restaurant = self.restaurant_service.get_by_id(restaurant_id)
        if not restaurant:
            raise ValueError(f"Restaurant {restaurant_id} not found.")

        # Check operating hours
        start_str, end_str = restaurant.operating_hours.split('-')
        op_start = datetime.strptime(start_str, "%H:%M").time()
        op_end = datetime.strptime(end_str, "%H:%M").time()
        req_time = datetime.strptime(target_time, "%H:%M").time()

        if not (op_start <= req_time <= op_end):
            return False

        table_type = self._get_table_capacity(party_size)
        table_type_attr = table_type.replace("-", "_")
        total_tables = getattr(restaurant.available_tables, table_type_attr, 0)

        # Count existing bookings for this table type, date, and hour
        try:
            req_dt = datetime.strptime(f"{target_date} {target_time}", "%Y-%m-%d %H:%M")
        except ValueError:
            raise ValueError(f"Invalid date or time format provided by tools. Date must be YYYY-MM-DD (got {target_date}) and time must be HH:MM 24hr format (got {target_time}). Please correct this and try assigning the booking again.")
        
        overlapping_bookings = 0
        for b in self._bookings:
            if b.status in [BookingStatus.CANCELLED, BookingStatus.COMPLETED]:
                continue
            if b.restaurant_id == restaurant_id and b.date == target_date:
                b_dt = datetime.strptime(f"{b.date} {b.time}", "%Y-%m-%d %H:%M")
                diff = abs((req_dt - b_dt).total_seconds()) / 3600.0
                if diff < 2.0:
                    b_table_type = self._get_table_capacity(b.party_size)
                    if b_table_type == table_type:
                        overlapping_bookings += 1

        return overlapping_bookings < total_tables

    def create_booking(self, booking_in: BookingCreate) -> Booking:
        is_available = self.check_availability(
            booking_in.restaurant_id, booking_in.date, booking_in.time, booking_in.party_size
        )
        if not is_available:
            raise ValueError("No tables available for the requested time and party size.")

        booking_id = f"BK-{uuid.uuid4().hex[:6].upper()}"
        booking = Booking(
            id=booking_id,
            **booking_in.model_dump()
        )
        self._bookings.append(booking)
        self._save_data()
        return booking

    def get_booking(self, booking_id: str) -> Optional[Booking]:
        for b in self._bookings:
            if b.id == booking_id:
                return b
        return None

    def modify_booking(self, booking_id: str, update_data: BookingUpdate) -> Booking:
        booking = self.get_booking(booking_id)
        if not booking:
            raise ValueError(f"Booking {booking_id} not found.")

        # Temporarily cancel to check new availability
        original_date = booking.date
        original_time = booking.time
        original_size = booking.party_size
        original_status = booking.status

        booking.status = BookingStatus.CANCELLED
        
        new_date = update_data.date or original_date
        new_time = update_data.time or original_time
        new_size = update_data.party_size or original_size

        is_available = self.check_availability(
            booking.restaurant_id, new_date, new_time, new_size
        )

        if not is_available:
            booking.status = original_status
            raise ValueError("No tables available for the requested modification.")

        booking.status = original_status if original_status != BookingStatus.CANCELLED else BookingStatus.MODIFIED
        if original_status == BookingStatus.CONFIRMED:
            booking.status = BookingStatus.MODIFIED
            
        booking.date = new_date
        booking.time = new_time
        booking.party_size = new_size
        self._save_data()
        return booking

    def cancel_booking(self, booking_id: str, reason: str) -> Booking:
        booking = self.get_booking(booking_id)
        if not booking:
            raise ValueError(f"Booking {booking_id} not found.")
        
        booking.status = BookingStatus.CANCELLED
        booking.cancellation_reason = reason
        self._save_data()
        return booking
