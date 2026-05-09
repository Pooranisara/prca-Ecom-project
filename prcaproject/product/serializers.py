from rest_framework import serializers
from .models import Product, Inventory


class ProductSerializer(serializers.ModelSerializer):
    parent = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(),
        allow_null=True,
        required=False
    )

    class Meta:
        model = Product
        fields = '__all__'
        read_only_fields = ['created_by', 'created_at', 'updated_at']


class InventorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Inventory
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at', 'created_by', 'updated_by', 'deleted_at', 'deleted_by', 'delete_status']


class ProductCreateSerializer(serializers.ModelSerializer):
    # Flatten inventory fields to support multipart/form-data in Swagger
    stock_in_hub = serializers.IntegerField(write_only=True, default=0)
    Total_stock = serializers.IntegerField(write_only=True, default=0)

    class Meta:
        model = Product
        fields = [
            'id', 'product_name', 'product_price', 'brand', 'category', 
            'Discription', 'media', 'parent', 'stock_in_hub', 'Total_stock',
            'latitude', 'longitude'
        ]

    def create(self, validated_data):
        from django.db import transaction
        # Extract inventory data from the flat fields
        stock_in_hub = validated_data.pop('stock_in_hub', 0)
        Total_stock = validated_data.pop('Total_stock', 0)
        
        # Validate global limit of 100
        if Total_stock > 100:
            raise serializers.ValidationError({"Total_stock": "Total stock cannot exceed the global limit of 100."})
            
        with transaction.atomic():
            # Assign created_by if available in context
            request = self.context.get('request')
            if request and request.user.is_authenticated:
                validated_data['created_by'] = request.user
                
            product = Product.objects.create(**validated_data)
            
            # Create Inventory linked to this product
            Inventory.objects.create(
                product=product, 
                stock_in_hub=stock_in_hub, 
                Total_stock=Total_stock
            )
            
            return product

from .models import InventoryLog

class InventoryLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = InventoryLog
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at', 'created_by', 'updated_by', 'deleted_at', 'deleted_by', 'delete_status']