
from rest_framework import serializers
from .models import ShippingAddress, Order, OrderItem, Cart, CartItem
from products.serializers import ProductSerializer
from products.models import Product

class ShippingAddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShippingAddress
        fields = "__all__"
        read_only_fields = ("user",)

class CartItemSerializer(serializers.ModelSerializer):
    product_detail = ProductSerializer(source="product", read_only=True)
    class Meta:
        model = CartItem
        fields = ("id","product","quantity","product_detail")

class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    class Meta:
        model = Cart
        fields = ("id","user","items")
        read_only_fields=("user",)

class OrderItemSerializer(serializers.ModelSerializer):
    product_detail = ProductSerializer(source="product", read_only=True)
    class Meta:
        model = OrderItem
        fields = ("id","product","quantity","price","product_detail")

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)
    class Meta:
        model = Order
        fields = ("id","user","shipping_address","total","status","admin_notes","created_at","items")
        read_only_fields=("user","status","total")

    def create(self, validated_data):
        items_data = validated_data.pop("items")
        order = Order.objects.create(**validated_data)
        total = 0
        for item in items_data:
            product = item["product"]
            qty = item["quantity"]
            price = product.price
            total += price * qty
            OrderItem.objects.create(order=order, product=product, quantity=qty, price=price)
            # reduce stock
            product.stock = max(0, product.stock - qty)
            product.save()
        order.total = total
        order.save()
        return order
