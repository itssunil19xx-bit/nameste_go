from rest_framework import serializers
from .models import Category, Restaurant, FoodItem


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class FoodItemSerializer(serializers.ModelSerializer):
    # This shows the category name instead of just the ID
    category_name = serializers.ReadOnlyField(source='category.name')

    class Meta:
        model = FoodItem
        fields = ['id', 'name', 'price',
                  'description', 'image', 'category_name']


class RestaurantSerializer(serializers.ModelSerializer):
    # This nests the food items inside the restaurant data
    items = FoodItemSerializer(many=True, read_only=True)

    class Meta:
        model = Restaurant
        fields = ['id', 'name', 'address', 'location', 'is_active', 'items']
