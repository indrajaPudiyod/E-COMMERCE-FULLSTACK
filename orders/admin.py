from django.contrib import admin
from .models import Order, OrderItem, ShippingAddress, Cart, CartItem
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(ShippingAddress)
admin.site.register(Cart)
admin.site.register(CartItem)
