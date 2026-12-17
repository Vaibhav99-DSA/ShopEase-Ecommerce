
from django.db import models

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('electronics', 'Electronics & Gadgets'),
        ('fashion', 'Fashion & Clothing'),
        ('accessories', 'Footwear & Accessories'),
        ('home', 'Home & Kitchen'),
        ('beauty', 'Beauty & Personal Care'),
        ('sports', 'Sports & Fitness'),
        ('office', 'Books, Stationery & Office'),
        ('lifestyle', 'Toys & Lifestyle'),
    ]

    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/')
    category = models.CharField(
        max_length=100,
        choices=CATEGORY_CHOICES
    )
    stock = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
