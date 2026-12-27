from django.db import models

# Create your models he
class Category(models.Model):
    catid = models.IntegerField(primary_key=True)
    catname = models.CharField(max_length=20)

    def __str__(self):
       return str(self.catname)
    

class Products(models.Model):
    prdno = models.IntegerField(primary_key=True)
    prdname = models.CharField(max_length=20)
    quantity = models.IntegerField()
    price = models.IntegerField()
    category=models.ForeignKey( Category, on_delete=models.SET_NULL,null=True)
    picture = models.ImageField(upload_to='images/', null=True, blank=True)
    desc = models.CharField(max_length=1000,null=True)
    video = models.FileField(upload_to='videos/', null=True)

    def __str__(self):
        return str(self.prdname)


