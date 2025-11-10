
from rest_framework import viewsets, permissions, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils.text import slugify
from .models import Product
from .serializers import ProductSerializer
from users.permissions import IsAdminRole
import csv
import io

class ProductAdminViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by("-created_at")
    serializer_class = ProductSerializer
    permission_classes = [IsAdminRole]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name","slug","category","description"]
    ordering_fields = ["price","created_at","name","stock"]

    def perform_destroy(self, instance):
        # soft delete
        instance.is_active = False
        instance.save()

    @action(detail=False, methods=["post"])
    def import_csv(self, request):
        file = request.FILES.get("file")
        if not file:
            return Response({"error":"file required"}, status=400)
        decoded = file.read().decode("utf-8")
        reader = csv.DictReader(io.StringIO(decoded))
        created = 0
        for row in reader:
            slug = row.get("slug") or slugify(row.get("name",""))
            Product.objects.update_or_create(
                slug=slug,
                defaults={
                    "name": row.get("name",""),
                    "category": row.get("category",""),
                    "weight": row.get("weight") or None,
                    "price": row.get("price") or 0,
                    "stock": row.get("stock") or 0,
                    "description": row.get("description",""),
                    "is_active": True,
                }
            )
            created += 1
        return Response({"success": True, "count": created})
