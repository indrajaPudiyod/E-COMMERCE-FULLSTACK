
from rest_framework.routers import DefaultRouter
from .views_admin import ProductAdminViewSet

router = DefaultRouter()
router.register(r'products', ProductAdminViewSet, basename='products-admin')
urlpatterns = router.urls
