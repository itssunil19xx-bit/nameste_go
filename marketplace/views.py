from rest_framework import viewsets
from django.contrib.gis.geos import Point
from django.contrib.gis.db.models.functions import Distance
from .models import Restaurant, Category, FoodItem
from .serializers import RestaurantSerializer, CategorySerializer, FoodItemSerializer


class RestaurantViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint that lists restaurants and allows searching by distance.
    """
    serializer_class = RestaurantSerializer
    queryset = Restaurant.objects.filter(is_active=True)

    def get_queryset(self):
        queryset = super().get_queryset()

        # Get user coordinates from URL: /api/restaurants/?lat=27.7&lng=85.3
        lat = self.request.query_params.get('lat')
        lng = self.request.query_params.get('lng')

        if lat and lng:
            user_location = Point(float(lng), float(lat), srid=4326)
            # Annotate each restaurant with its distance from the user
            queryset = queryset.annotate(
                distance=Distance('location', user_location)
            ).order_by('distance')

        return queryset


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class FoodItemViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = FoodItem.objects.all()
    serializer_class = FoodItemSerializer

    def get_queryset(self):
        # Optional: Filter food items by restaurant if an ID is provided
        # URL Example: /api/food-items/?restaurant_id=1
        queryset = FoodItem.objects.all()
        restaurant_id = self.request.query_params.get('restaurant_id')
        if restaurant_id:
            queryset = queryset.filter(restaurant_id=restaurant_id)
        return queryset
