
from rest_framework import viewsets, permissions, filters
from .models import Product
from .serializers import ProductSerializer

class ProductPublicViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Product.objects.filter(is_active=True).order_by("-created_at")
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name","slug","category","description"]
    ordering_fields = ["price","created_at","name"]
