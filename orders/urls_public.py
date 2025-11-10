
from rest_framework.routers import DefaultRouter
from .views_public import ShippingAddressViewSet, OrderViewSet, CartViewSet

router = DefaultRouter()
router.register(r'addresses', ShippingAddressViewSet, basename='addresses')
router.register(r'', OrderViewSet, basename='orders')

# Manual routes for cart
from django.urls import path
cart = CartViewSet.as_view({"get":"list"})
cart_add = CartViewSet.as_view({"post":"add"})
cart_remove = CartViewSet.as_view({"post":"remove"})
cart_clear = CartViewSet.as_view({"post":"clear"})

urlpatterns = router.urls + [
    path('cart/', cart, name='cart-list'),
    path('cart/add/', cart_add, name='cart-add'),
    path('cart/remove/', cart_remove, name='cart-remove'),
    path('cart/clear/', cart_clear, name='cart-clear'),
]
