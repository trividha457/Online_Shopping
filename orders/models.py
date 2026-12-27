from django.db import models
from django.contrib.auth.models import User
from products.models import Products

# Create your models here.

class Orders(models.Model):
    orderno = models.AutoField(primary_key=True)
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    created_at = models.DateField(auto_now_add=True)

class OrderItems(models.Model):
    oorderitemno = models.AutoField(primary_key=True)
    order = models.ForeignKey(Orders,on_delete=models.CASCADE)
    product = models.ForeignKey(Products,on_delete=models.CASCADE)  
    quentity=models.IntegerField()
    amount =models.IntegerField()  

