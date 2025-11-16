from rest_framework import generics, status
from .models import Product
from .serializers import ProductSerializer
from rest_framework.permissions import IsAuthenticated
from core.permissions import CanManageProducts
from rest_framework.response import Response


class ProductListCreateDeleteView(generics.ListCreateAPIView):
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated, CanManageProducts]

    def get_queryset(self):
        return Product.objects.filter(company=self.request.user.company, is_active=True)
    
    def delete(self, request, *args, **kwargs):
        ids = request.data.get("ids", [])
        if not ids:
            return Response({"detail": "No product IDs provided."}, status=status.HTTP_400_BAD_REQUEST)

        products = Product.objects.filter(id__in=ids, company=request.user.company)
        if not products.exists():
            return Response({"detail": "No products found for deletion."}, status=status.HTTP_404_NOT_FOUND)

        count = products.count()
        products.update(is_active=False)
        return Response({"detail": f"{count} product(s) soft-deleted."}, status=status.HTTP_200_OK)
