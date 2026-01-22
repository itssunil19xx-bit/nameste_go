from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        CUSTOMER = "CUSTOMER", "Customer"
        DRIVER = "DRIVER", "Driver"
        VENDOR = "VENDOR", "Vendor"

    role = models.CharField(
        max_length=15, choices=Role.choices, default=Role.CUSTOMER)
    phone_number = models.CharField(
        max_length=15, unique=True, null=True, blank=True)

    def __str__(self):
        return f"{self.username}"-{self.Role}
