from django.db import models
from django.contrib.auth.models import User
from datetime import date

class FoodItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    quantity = models.IntegerField()
    expiry_date = models.DateField()

    def is_expired(self):
        return self.expiry_date < date.today()

    def is_expiring_soon(self):
        return 0 <= (self.expiry_date - date.today()).days <= 3

    def __str__(self):
        return self.name
