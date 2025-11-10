
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('django-admin/', admin.site.urls),
    path('api/auth/', include('users.urls')),
    path('api/products/', include('products.urls_public')),
    path('api/admin/', include('products.urls_admin')),
    path('api/admin/', include('orders.urls_admin')),
    path('api/orders/', include('orders.urls_public')),
    path('', include('adminpanel.urls')),  # Simple HTML admin UI (templates + JS)
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
