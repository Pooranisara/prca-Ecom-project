from django.urls import path
from .views import brand_list, brand_create, update_brand, delete_brand

urlpatterns = [
    path('brands/', brand_list, name='brand-list'),
    path('brands/create/', brand_create, name='brand-create'),
    path('brands/update/<uuid:pk>/', update_brand, name='brand-update'),
    path('brands/delete/<uuid:pk>/', delete_brand, name='brand-delete'),
]