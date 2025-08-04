from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Customer(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    Receipt_No = models.CharField(max_length=50)
    Good_purchased = models.CharField(max_length=100)

    def __str__(self):
        return self.name


from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField()
    date_added = models.DateTimeField(auto_now_add=True)
    discount_range = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name

class Order(models.Model):
    customer = models.CharField(max_length=100)
    products = models.CharField(max_length=255)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=10, choices=[('Pending','Pending'),('Completed','Completed'),('Canceled','Canceled')], default='Pending')
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - {self.customer}"

    def __str__(self):
        return f"Order #{self.id} - {self.customer}"
