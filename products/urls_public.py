
from rest_framework.routers import DefaultRouter
from .views_public import ProductPublicViewSet

router = DefaultRouter()
router.register(r'', ProductPublicViewSet, basename='products-public')
urlpatterns = router.urls
