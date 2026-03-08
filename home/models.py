# models.py
from django.db import models

class Product(models.Model):
    STATUS_CHOICES = [
        ("In Stock", "In Stock"),
        ("Low Stock", "Low Stock"),
        ("Out of Stock", "Out of Stock"),
    ]

    name = models.CharField(max_length=255)
    sku = models.CharField(max_length=50, unique=True)
    category = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Out of Stock")
    updated = models.DateField(auto_now=True)

    def save(self, *args, **kwargs):
        # auto-set status based on quantity
        if self.quantity > 20:
            self.status = "In Stock"
        elif 0 < self.quantity <= 20:
            self.status = "Low Stock"
        else:
            self.status = "Out of Stock"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.sku})"