from django.urls import path
from .views import (
    product_list, product_create, product_create_with_inventory, update_product, delete_product,
    inventory_list, inventory_create, update_inventory, delete_inventory,
    inventory_log_list, inventory_log_create, update_inventory_log,
    get_weather, get_city_distance_duration, get_direction_by_lat_lon
)

urlpatterns = [
    # Product URLs
    path('products/', product_list, name='product-list'),
    path('products/create/', product_create, name='product-create'),
    path('products/create-with-inventory/', product_create_with_inventory, name='product-create-with-inventory'),
    path('products/update/<uuid:pk>/', update_product, name='product-update'),
    path('products/delete/<uuid:pk>/', delete_product, name='product-delete'),

    # Inventory URLs
    path('inventory/', inventory_list, name='inventory-list'),
    path('inventory/create/', inventory_create, name='inventory-create'),
    path('inventory/update/<uuid:pk>/', update_inventory, name='inventory-update'),
    path('inventory/delete/<uuid:pk>/', delete_inventory, name='inventory-delete'),
    
    # InventoryLog URLs
    path('inventory-logs/', inventory_log_list, name='inventory-log-list'),
    path('inventory-logs/create/', inventory_log_create, name='inventory-log-create'),
    path('inventory-logs/update/<uuid:pk>/', update_inventory_log, name='inventory-log-update'),

    # Weather URL
    path('weather/', get_weather, name='get-weather'),

    # Direction URLs
    path('products/city-direction/', get_city_distance_duration, name='city-direction'),
    path('products/direction-by-lat-lon/', get_direction_by_lat_lon, name='direction-by-lat-lon'),
]