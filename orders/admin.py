from django.contrib import admin
from .models import Cart, CartItem, Order, OrderItem, Invoice

admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Invoice)
