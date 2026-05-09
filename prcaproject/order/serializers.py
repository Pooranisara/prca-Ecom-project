from rest_framework import serializers
from .models import Order, OrderItem, OrderHistory
from product.serializers import ProductSerializer

class OrderItemSerializer(serializers.ModelSerializer):
    product_details = ProductSerializer(source='product', read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'order', 'product', 'product_details', 'quantity', 'price', 'total_price']

class OrderHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderHistory
        fields = ['id', 'order', 'status', 'created_at', 'changed_by', 'remarks']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    history = OrderHistorySerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = [
            'id', 'user', 'cart_id', 'total_amount', 'status', 'payment_status', 
            'shipping_address', 'billing_address', 'items', 'history',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']
