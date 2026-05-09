from rest_framework import serializers
from .models import Permission, EntityPermission

class PermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Permission
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at', 'delete_status']

class EntityPermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = EntityPermission
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at', 'delete_status']
