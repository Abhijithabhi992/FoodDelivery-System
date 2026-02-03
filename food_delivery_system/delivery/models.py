from django.db import models
from orders.models import Order

class DeliveryLocation(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    latitude = models.FloatField(default=0)
    longitude = models.FloatField(default=0)
