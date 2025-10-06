from django.db import models
from django.db import models

class Product(models.Model):
    product_name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='photos/products', blank=True)

    def __str__(self):
        return self.product_name
# shop_app/models.py
from django.db import models
from django.utils import timezone

class Product(models.Model):
    product_name = models.CharField(max_length=200)
    price = models.FloatField()
    image = models.ImageField(upload_to='products/')
    brand = models.CharField(max_length=100, blank=True)
    category = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.product_name

class Cart(models.Model):
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Cart {self.id}"

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    @property
    def sub_total(self):
        return self.product.price * self.quantity

    def __str__(self):
        return f"{self.product.product_name} ({self.quantity})"

# Create your models here.
