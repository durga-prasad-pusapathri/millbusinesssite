from django.db import models

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('Flours', 'Flours'),
        ('Oils', 'Oils'),
        ('Grains', 'Grains'),
        ('Pulses', 'Pulses'),
        ('Spices', 'Spices'),
        ('Powders', 'Powders'),
        ('Other', 'Other'),
    ]
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)  # ₹999999.99
    unit = models.CharField(max_length=10, default="kg")         # "kg" or "liter"
    image = models.URLField(blank=True)                          # Image link, or blank
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='Other')

    def __str__(self):
        return self.name
