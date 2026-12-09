from django.contrib import admin
from .models import *
# Register your models here.
admin.site.register(Category)

class MenuAdmin(admin.ModelAdmin):
   list_display = ('id','name', 'price', 'category')
   search_fields = ('name', 'category__name')     # Menu.objects.filter(name)
   list_filter = ('category__name',)               # Menu.objects.filter(category__name= "..", price = 150)
admin.site.register(Menu, MenuAdmin)

class TableAdmin(admin.ModelAdmin):
   list_display = ('name','is_available', 'reservation')
   list_filter = ('is_available',)
admin.site.register(Table, TableAdmin)

class InventoryAdmin(admin.ModelAdmin):
   list_display = ('name','stock')
   search_fields = ('name',)
admin.site.register(Inventory, InventoryAdmin)

class OrderItemInline(admin.TabularInline):           # StackInline
   model = OrderItem
   extra = 0
   autocomplete_fields = ('menu',)

class OrderAdmin(admin.ModelAdmin):
   list_display = ('id', 'user','table', 'status', 'payment_status','total_price')
   list_filter = ('status', 'payment_status',)
   search_fields = ('table__name', 'user__username')
   inlines = [OrderItemInline]

admin.site.register(Order, OrderAdmin)
# admin.site.register(OrderItem)

# gitignore file
# .env file create
# git add
# github push