from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=50)
    price = models.IntegerField()
    desc = models.TextField(max_length=5000)
    image = models.ImageField(upload_to='uploads')

    def __str__(self):
        return self.name
    
class Cart(models.Model):
    name = models.CharField(max_length=50)
    price = models.IntegerField()
    desc = models.TextField(max_length=5000)
    image = models.ImageField(upload_to='uploads')
    quantity=models.IntegerField(default=1)
    total_price = models.IntegerField()
    host=models.ForeignKey(to=User, on_delete=models.CASCADE)

    def __str__(self):
       return self.name
    
class Address(models.Model):
    deliverytype  = models.CharField()
    addresstype = models.CharField()
    firstname = models.CharField(max_length=20)
    lastname = models.CharField(max_length=20)
    deliveryaddress = models.CharField(max_length=300)
    email = models.EmailField()
    phonenumber = models.IntegerField(max_length=10)
    host = models.ForeignKey(to=User, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.firstname
    