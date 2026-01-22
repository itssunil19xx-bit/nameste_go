from django.contrib.gis.db import models  # Correct for PostGIS
from django.conf import settings


class Category(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='categories/', null=True, blank=True)

    class Meta:
        verbose_name_plural = "Categories"  # Fixes "Categorys" in Admin

    def __str__(self):
        return self.name


class Restaurant(models.Model):
    vendor = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, limit_choices_to={'role': 'VENDOR'})
    name = models.CharField(max_length=255)
    address = models.TextField()
    # SRID 4326 is standard GPS (Lat/Long)
    location = models.PointField(srid=4326, null=True, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class FoodItem(models.Model):
    restaurant = models.ForeignKey(
        Restaurant, on_delete=models.CASCADE, related_name='items')
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True)
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='food_items/', null=True, blank=True)

    def __str__(self):
        # Using getattr to safely handle potential null restaurants
        res_name = getattr(self.restaurant, 'name', 'No Restaurant')
        return f"{self.name} ({res_name})"
