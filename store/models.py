from django.db import models
import datetime

# Create your models here.

class Category(models.Model):
    categoryname = (models.CharField(max_length=50))

    def __str__(self):
        return self.categoryname


class product(models.Model):
    productname= (models.CharField(max_length=100))
    price = (models.DecimalField(max_digits=10,decimal_places=2))
    category = (models.ForeignKey(Category, on_delete=models.CASCADE))
    description = (models.TextField(blank=True, null=True))
    image= (models.ImageField(upload_to='products/'))

    def __str__(self):
        return self.productname


class Customer(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    phone = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"



class Order(models.Model):
    product = models.ForeignKey(product, on_delete=models.CASCADE)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    price = models.IntegerField()
    address = models.CharField(max_length=255, default='', blank=True)
    phone = models.CharField(max_length=20, default='', blank=True)
    date = models.DateField(default=datetime.datetime.today)
    status = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.customer.first_name} - {self.product.productname}"









