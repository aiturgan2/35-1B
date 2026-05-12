from django.urls import path
from app.product.views import (
    ProductListCreateAPIView,
    ProductRetrieveAPIView,
    OrderListCreateAPIView,
)

urlpatterns = [
    path('products/', ProductListCreateAPIView.as_view(), name='product-list'),
    path('products/<int:pk>/', ProductRetrieveAPIView.as_view(), name='product-detail'),
    path('orders/', OrderListCreateAPIView.as_view(), name='order-list'),
]
