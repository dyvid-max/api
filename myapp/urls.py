from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet, ProductListCreateView, ProductDetailView

router = DefaultRouter()
router.register(r'students', StudentViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('products/', ProductListCreateView.as_view(), name='product-list'),
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product-detail'),
]
