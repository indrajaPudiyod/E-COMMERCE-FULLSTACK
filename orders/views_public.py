
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import ShippingAddress, Order, OrderItem, Cart, CartItem
from .serializers import ShippingAddressSerializer, OrderSerializer, CartSerializer, CartItemSerializer
from products.models import Product

class ShippingAddressViewSet(viewsets.ModelViewSet):
    serializer_class = ShippingAddressSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self):
        return ShippingAddress.objects.filter(user=self.request.user).order_by("-created_at")
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class CartViewSet(viewsets.ViewSet):
    permission_classes = [permissions.IsAuthenticated]
    def list(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        return Response(CartSerializer(cart).data)
    @action(detail=False, methods=["post"])
    def add(self, request):
        product_id = request.data.get("product")
        qty = int(request.data.get("quantity", 1))
        if not product_id:
            return Response({"error":"product required"}, status=400)
        cart, _ = Cart.objects.get_or_create(user=request.user)
        from products.models import Product
        try:
            product = Product.objects.get(pk=product_id, is_active=True)
        except Product.DoesNotExist:
            return Response({"error":"product not found"}, status=404)
        item, created = CartItem.objects.get_or_create(cart=cart, product=product)
        if not created:
            item.quantity += qty
        else:
            item.quantity = qty
        item.save()
        return Response(CartSerializer(cart).data)
    @action(detail=False, methods=["post"])
    def remove(self, request):
        item_id = request.data.get("item_id")
        if not item_id:
            return Response({"error":"item_id required"}, status=400)
        try:
            CartItem.objects.get(id=item_id, cart__user=request.user).delete()
        except CartItem.DoesNotExist:
            return Response({"error":"not found"}, status=404)
        cart, _ = Cart.objects.get_or_create(user=request.user)
        return Response(CartSerializer(cart).data)
    @action(detail=False, methods=["post"])
    def clear(self, request):
        CartItem.objects.filter(cart__user=request.user).delete()
        cart, _ = Cart.objects.get_or_create(user=request.user)
        return Response(CartSerializer(cart).data)

class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).order_by("-created_at")
    def create(self, request, *args, **kwargs):
        # Create order from posted items
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=request.user)
        # clear cart
        from .models import CartItem, Cart
        CartItem.objects.filter(cart__user=request.user).delete()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
