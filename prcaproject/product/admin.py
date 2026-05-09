from django.contrib import admin
from .models import Product
from media.models import ProductImage


# 🔹 Product Image Admin
@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ['id', 'product', 'media']
    search_fields = ['product__product_name']
    list_filter = ['product']


# 🔹 Product Admin
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = [
        'id',
        'product_name',
        'product_price',
        'brand',
        'category',
        'parent',
        'created_at',
        'delete_status'
    ]
    search_fields = ['product_name', 'brand__name']
    list_filter = ['brand', 'category', 'delete_status', 'created_at']
    readonly_fields = [ 'created_at', 'updated_at']

from .models import Inventory, InventoryLog

@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'product', 'stock_in_hub', 'Total_stock', 'created_at']
    search_fields = ['product__product_name']

@admin.register(InventoryLog)
class InventoryLogAdmin(admin.ModelAdmin):
    list_display = ['id', 'product', 'stock', 'type', 'created_at']
    list_filter = ['type', 'created_at']
    search_fields = ['product__product_name']
