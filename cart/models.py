from django.db import models
from django.contrib.auth.models import User
from products.models import Products

# Create your models here.

class Cart(models.Model):
    cartno = models.AutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    created_at = models.DateField(auto_now_add=True)

class CartItems(models.Model):
    cartitemno = models.AutoField(primary_key=True)
    cart = models.ForeignKey(Cart,on_delete=models.CASCADE)
    products = models.ForeignKey(Products,on_delete=models.CASCADE)
    quantity = models.IntegerField()


