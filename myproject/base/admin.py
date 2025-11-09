from django.contrib import admin
from . import models

# Register your models here.

class ProductAdmin(admin.ModelAdmin):
    model = models.Product
    list_display = ['id','name','price','desc','image']
admin.site.register(models.Product,ProductAdmin)


class CartAdmin(admin.ModelAdmin):
    model=models.Cart
    list_display=['id','name','price','desc','image','quantity','total_price','host']
admin.site.register(models.Cart,CartAdmin)

class AddressAdmin(admin.ModelAdmin):
    models = models.Address
    list_display = ['id','deliverytype','addresstype','firstname','lastname','deliveryaddress','email','phonenumber','host']
admin.site.register(models.Address,AddressAdmin)