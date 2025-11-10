
from rest_framework import viewsets, permissions, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Order
from .serializers import OrderSerializer
from users.permissions import IsAdminRole
import csv
from django.http import HttpResponse

class OrderAdminViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Order.objects.all().order_by("-created_at")
    serializer_class = OrderSerializer
    permission_classes = [IsAdminRole]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["id","user__email"]
    ordering_fields = ["created_at","total","status"]

    @action(detail=True, methods=["put"])
    def status(self, request, pk=None):
        order = self.get_object()
        new_status = request.data.get("status")
        valid = dict(order.STATUS).keys()
        if new_status not in valid:
            return Response({"error":"invalid status"}, status=400)
        order.status = new_status
        order.save()
        return Response({"success": True, "order": OrderSerializer(order).data})

    @action(detail=True, methods=["put"])
    def notes(self, request, pk=None):
        order = self.get_object()
        order.admin_notes = request.data.get("admin_notes","")
        order.save()
        return Response({"success": True, "order": OrderSerializer(order).data})

    @action(detail=False, methods=["post"])
    def export(self, request):
        ids = request.data.get("ids", [])
        qs = self.get_queryset().filter(id__in=ids) if ids else self.get_queryset()
        # Stream CSV
        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = 'attachment; filename="orders.csv"'
        writer = csv.writer(response)
        writer.writerow(["OrderID","User","Total","Status","CreatedAt"])
        for o in qs:
            writer.writerow([o.id, o.user.email, o.total, o.status, o.created_at.isoformat()])
        return response
