import json
import os
from typing import List, Optional
from ..models.restaurant import Restaurant, RestaurantSearchFilter

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
RESTAURANTS_FILE = os.path.join(DATA_DIR, "restaurants.json")

class RestaurantService:
    def __init__(self):
        self._restaurants = self._load_data()

    def _load_data(self) -> List[Restaurant]:
        if not os.path.exists(RESTAURANTS_FILE):
            return []
        with open(RESTAURANTS_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return [Restaurant(**r) for r in data]

    def get_all(self) -> List[Restaurant]:
        return self._restaurants

    def get_by_id(self, restaurant_id: str) -> Optional[Restaurant]:
        for r in self._restaurants:
            if r.id == restaurant_id:
                return r
        return None

    def search(self, filter_opts: RestaurantSearchFilter) -> List[Restaurant]:
        results = self._restaurants
        
        if filter_opts.cuisine:
            results = [r for r in results if filter_opts.cuisine.lower() in r.cuisine_type.lower()]
            
        if filter_opts.location:
            results = [r for r in results if filter_opts.location.lower() in r.address.lower()]
            
        if filter_opts.price_range:
            results = [r for r in results if r.price_range == filter_opts.price_range]
            
        if filter_opts.rating_min is not None:
            results = [r for r in results if r.rating >= filter_opts.rating_min]
            
        if filter_opts.dietary_options:
            for opt in filter_opts.dietary_options:
                attr_name = opt.replace("-", "_").lower()
                results = [r for r in results if getattr(r.dietary_options, attr_name, False)]
            
        return results
