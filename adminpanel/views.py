
from django.shortcuts import render

def admin_login_page(request):
    return render(request, "adminpanel/login.html")

def dashboard(request):
    return render(request, "adminpanel/dashboard.html")

def products_page(request):
    return render(request, "adminpanel/products.html")

def orders_page(request):
    return render(request, "adminpanel/orders.html")

def order_detail_page(request, order_id):
    return render(request, "adminpanel/order_detail.html", {"order_id": order_id})
