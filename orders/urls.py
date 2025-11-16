from django.urls import path
from .views import OrderCreateListView, OrderExportCSVView


urlpatterns = [
    path('orders/', OrderCreateListView.as_view(), name='orders-list-create'),
    path('orders/export/', OrderExportCSVView.as_view(), name='orders-export-csv'),
]
