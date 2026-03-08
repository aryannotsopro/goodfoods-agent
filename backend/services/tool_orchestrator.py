import json
from typing import Dict, Any
from ..tools import (
    search_restaurants, get_restaurant_details, check_availability,
    make_reservation, modify_reservation, cancel_reservation,
    get_booking_status, get_recommendations
)
from .restaurant_service import RestaurantService
from .booking_service import BookingService
from ..models.restaurant import RestaurantSearchFilter
from ..models.booking import BookingCreate, BookingUpdate

def _compact_restaurant(r) -> dict:
    """Return only the essential fields to minimize token usage."""
    return {
        "id": r.id,
        "name": r.name,
        "cuisine": r.cuisine_type,
        "address": r.address,
        "price": r.price_range,
        "rating": r.rating,
        "hours": r.operating_hours,
    }

class ToolOrchestrator:
    def __init__(self):
        self.restaurant_service = RestaurantService()
        self.booking_service = BookingService()

    def get_all_tool_schemas(self):
        return [
            search_restaurants.get_schema(),
            check_availability.get_schema(),
            make_reservation.get_schema(),
            modify_reservation.get_schema(),
            cancel_reservation.get_schema(),
        ]

    def execute_tool(self, name: str, arguments: str) -> str:
        try:
            args = json.loads(arguments)
        except json.JSONDecodeError:
            return "Error: Invalid JSON arguments provided."

        try:
            if name == "search_restaurants":
                filter_obj = RestaurantSearchFilter(**args)
                results = self.restaurant_service.search(filter_obj)
                if not results:
                    return "No restaurants found matching those criteria. Try removing the location filter or changing cuisine."
                # Return compact data to save tokens
                return json.dumps([_compact_restaurant(r) for r in results[:5]])

            elif name == "get_restaurant_details":
                r = self.restaurant_service.get_by_id(args.get("restaurant_id"))
                if not r:
                    return "Restaurant not found."
                return json.dumps(_compact_restaurant(r))

            elif name == "check_availability":
                is_avail = self.booking_service.check_availability(
                    args.get("restaurant_id"), args.get("date"),
                    args.get("time"), args.get("party_size")
                )
                return json.dumps({"available": is_avail})

            elif name == "make_reservation":
                create_obj = BookingCreate(**args)
                booking = self.booking_service.create_booking(create_obj)
                return json.dumps({"booking_id": booking.id, "status": booking.status.value, "restaurant_id": booking.restaurant_id, "date": booking.date, "time": booking.time, "party_size": booking.party_size})

            elif name == "modify_reservation":
                update_obj = BookingUpdate(
                    date=args.get("new_date"),
                    time=args.get("new_time"),
                    party_size=args.get("new_party_size")
                )
                booking = self.booking_service.modify_booking(args.get("booking_id"), update_obj)
                return json.dumps({"booking_id": booking.id, "status": booking.status.value})

            elif name == "cancel_reservation":
                booking = self.booking_service.cancel_booking(args.get("booking_id"), args.get("reason"))
                return json.dumps({"booking_id": booking.id, "status": "cancelled"})

            elif name == "get_booking_status":
                booking = self.booking_service.get_booking(args.get("booking_id"))
                if not booking:
                    return "Booking not found."
                return json.dumps({"booking_id": booking.id, "status": booking.status.value})

            elif name == "get_recommendations":
                budget = args.get("budget", "$$")
                filter_obj = RestaurantSearchFilter(price_range=budget)
                results = self.restaurant_service.search(filter_obj)
                top_results = results[:3] if results else self.restaurant_service.get_all()[:3]
                return json.dumps([_compact_restaurant(r) for r in top_results])

            else:
                return f"Error: Tool {name} not recognized."

        except ValueError as e:
            return f"Error: {str(e)}"
        except Exception as e:
            return f"Error executing tool: {str(e)}"
