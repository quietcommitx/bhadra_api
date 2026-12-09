from django.db import models
# from django.contrib.auth.models import User
from user.models import User
# Create your models here.
class Category(models.Model):
   name = models.CharField(max_length=100)     
   
   def __str__(self):
      return self.name

class Menu(models.Model):
   name = models.CharField(max_length=100)      
   description = models.TextField(null=True, blank=True)
   price = models.FloatField()
   category = models.ForeignKey(Category, on_delete= models.CASCADE)      

   def __str__(self):
      return self.name

class Table(models.Model):
   name = models.CharField(max_length=2)
   is_available = models.BooleanField(default=True)
   reservation = models.DateTimeField(null=True, blank = True)

   def __str__(self):
      return f"Table no.{self.name}"

class Inventory(models.Model):
   name = models.CharField(max_length=2)
   stock = models.IntegerField()
   minimum_stock = models.IntegerField()

   def __str__(self):
      return f"{self.name}- {self.stock}"

class Order(models.Model):
   status_CHOICES = [
      ("P", "Pending"),
      ("C", "Cancelled"),
      ("CP", "Completed"),
      ("D", "Delievered"),
   ]
   
   payment_choice = [
      ('P',"Pending"),
      ('PD','Paid'),
   ]
   user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
   table = models.ForeignKey(Table, on_delete=models.CASCADE, null=True, blank =True)
   total_price = models.DecimalField(null=True, blank=True,)
   status = models.CharField(max_length=2, choices=status_CHOICES, default='P')
   payment_status = models.CharField(max_length=2, choices = payment_choice, default= 'P')

class OrderItem(models.Model):
   order = models.ForeignKey(Order, on_delete=models.PROTECT, related_name='items')
   menu = models.ForeignKey(Menu, on_delete=models.PROTECT, related_name = 'items')
