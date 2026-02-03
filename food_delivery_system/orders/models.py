from django.db import models
from django.contrib.auth.models import User
from restaurants.models import Restaurant
from django.utils import timezone

class Order(models.Model):

    STATUS_CHOICES = [
        ('placed', 'Order Placed'),
        ('preparing', 'Preparing'),
        ('out', 'Out for Delivery'),
        ('delivered', 'Delivered'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    total_amount = models.DecimalField(
    max_digits=10,
    decimal_places=2,
    default=0.00
    )

    is_paid = models.BooleanField(default=False)
    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='placed'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    delivery_lat = models.FloatField(null=True, blank=True)
    delivery_lng = models.FloatField(null=True, blank=True)
