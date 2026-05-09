from django.urls import path
from .views import category_list, category_create, update_category, delete_category

urlpatterns = [
    path('categories/', category_list, name='category-list'),
    path('categories/create/', category_create, name='category-create'),
    path('categories/update/<uuid:pk>/', update_category, name='category-update'),
    path('categories/delete/<uuid:pk>/', delete_category, name='category-delete'),
]
