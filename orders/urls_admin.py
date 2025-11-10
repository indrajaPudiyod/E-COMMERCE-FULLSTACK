
from rest_framework.routers import DefaultRouter
from .views_admin import OrderAdminViewSet

router = DefaultRouter()
router.register(r'orders', OrderAdminViewSet, basename='orders-admin')
urlpatterns = router.urls
