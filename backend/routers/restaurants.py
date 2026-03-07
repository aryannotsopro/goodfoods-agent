from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from ..models.restaurant import Restaurant, RestaurantSearchFilter
from ..services.restaurant_service import RestaurantService

router = APIRouter(prefix="/api/restaurants", tags=["restaurants"])
service = RestaurantService()

@router.get("", response_model=List[Restaurant])
def get_restaurants():
    return service.get_all()

@router.get("/search", response_model=List[Restaurant])
def search_restaurants(
    cuisine: Optional[str] = None,
    location: Optional[str] = None,
    price_range: Optional[str] = None,
    rating_min: Optional[float] = None,
    dietary_options: Optional[List[str]] = Query(None)
):
    filter_opts = RestaurantSearchFilter(
        cuisine=cuisine,
        location=location,
        price_range=price_range,
        rating_min=rating_min,
        dietary_options=dietary_options
    )
    return service.search(filter_opts)

@router.get("/{restaurant_id}", response_model=Restaurant)
def get_restaurant(restaurant_id: str):
    r = service.get_by_id(restaurant_id)
    if not r:
        raise HTTPException(status_code=404, detail="Restaurant not found")
    return r
