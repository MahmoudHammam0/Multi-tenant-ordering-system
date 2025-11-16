import csv
from rest_framework import generics, status
from .models import Order
from .serializers import OrderSerializer
from rest_framework.permissions import IsAuthenticated
from core.permissions import CanManageOrders
from rest_framework.views import APIView
from django.http import HttpResponse
from rest_framework.response import Response


class OrderCreateListView(generics.ListCreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated, CanManageOrders]

    def get_queryset(self):
        return Order.objects.filter(company=self.request.user.company)
    
    def create(self, request, *args, **kwargs):
        data = request.data
        is_many = isinstance(data, list)
        
        if is_many:
            serializer = self.get_serializer(data=data, many=True)
            serializer.is_valid(raise_exception=True)
            self.perform_create(serializer)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return super().create(request, *args, **kwargs)
    
    def perform_create(self, serializer):
        serializer.save()


class OrderExportCSVView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        orders = Order.objects.filter(company=request.user.company)
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="orders.csv"'

        writer = csv.writer(response)
        writer.writerow(['ID', 'Product', 'Quantity', 'Status', 'Shipped At', 'Created By', 'Created At'])

        for order in orders:
            writer.writerow([
                order.id,
                order.product.name,
                order.quantity,
                order.status,
                order.shipped_at,
                order.created_by.username if order.created_by else '',
                order.created_at,
            ])
        return response
