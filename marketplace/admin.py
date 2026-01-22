
from django.contrib import admin
# Use GIS admin for the map widget
from django.contrib.gis import admin as gis_admin
from .models import Category, Restaurant, FoodItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Restaurant)
class RestaurantAdmin(gis_admin.GISModelAdmin):  # GISModelAdmin gives you a map!
    list_display = ('name', 'vendor', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name',)


@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'restaurant', 'price', 'category')
    # This line tells Django to fetch the restaurant name in the SAME query
    list_select_related = ('restaurant', 'category')
