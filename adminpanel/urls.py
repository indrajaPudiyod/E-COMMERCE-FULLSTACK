
from django.urls import path
from . import views

urlpatterns = [
    path('', views.admin_login_page, name='admin-login'),
    path('dashboard/', views.dashboard, name='admin-dashboard'),
    path('products/', views.products_page, name='admin-products'),
    path('orders/', views.orders_page, name='admin-orders'),
    path('orders/<int:order_id>/', views.order_detail_page, name='admin-order-detail'),
]
