import pytest
from backend.services.restaurant_service import RestaurantService
from backend.models.restaurant import RestaurantSearchFilter

def test_get_all_restaurants():
    service = RestaurantService()
    rest = service.get_all()
    assert len(rest) > 0

def test_search_restaurants():
    service = RestaurantService()
    # Search Italian
    filter_opts = RestaurantSearchFilter(cuisine="Italian")
    results = service.search(filter_opts)
    for r in results:
        assert "italian" in r.cuisine_type.lower()
