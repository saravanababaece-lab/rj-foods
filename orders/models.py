
from django.db import models
from django.contrib.auth.models import User


class Food(models.Model):

    CATEGORIES = [
        ('Biryani', 'Biryani'),
        ('Pizza', 'Pizza'),
        ('Burger', 'Burger'),
        ('South Indian', 'South Indian'),
        ('North Indian', 'North Indian'),
        ('Chinese', 'Chinese'),
        ('Desserts', 'Desserts'),
        ('Beverages', 'Beverages'),
        ('Snacks', 'Snacks'),
        ('Salads', 'Salads'),
    ]

    name = models.CharField(max_length=200)
    category = models.CharField(
        max_length=100, choices=CATEGORIES
    )
    description = models.TextField()
    price = models.DecimalField(
        max_digits=10, decimal_places=2
    )
    image = models.ImageField(
        upload_to='foods/', blank=True
    )
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Order(models.Model):

    PAYMENT_CHOICES = [
        ('COD', 'Cash on Delivery'),
        ('UPI', 'UPI Payment'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Preparing', 'Preparing'),
        ('Out for Delivery', 'Out for Delivery'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(
        User, on_delete=models.CASCADE
    )
    address = models.TextField()
    phone = models.CharField(max_length=15)
    payment_method = models.CharField(
        max_length=20, choices=PAYMENT_CHOICES
    )
    total = models.DecimalField(
        max_digits=10, decimal_places=2
    )
    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='Pending'
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Order {self.id} - {self.user.username}"


class OrderItem(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items'
    )
    food = models.ForeignKey(
        Food, on_delete=models.PROTECT
    )
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(
        max_digits=10, decimal_places=2
    )

    def __str__(self):
        return self.food.name
