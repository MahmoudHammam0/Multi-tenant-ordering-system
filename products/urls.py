from django.urls import path
from .views import ProductListCreateDeleteView


urlpatterns = [
    path('products/', ProductListCreateDeleteView.as_view(), name='products-list-create-delete'),
]
