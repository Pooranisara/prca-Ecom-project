from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, permission_classes, parser_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.parsers import MultiPartParser, FormParser
from .models import Permission, EntityPermission
from .serializers import PermissionSerializer, EntityPermissionSerializer
from drf_yasg.utils import swagger_auto_schema

# ─── EntityPermission CRUD ──────────────────────────────────────────────────

@swagger_auto_schema(method='get', responses={200: EntityPermissionSerializer(many=True)})
@api_view(['GET'])
@permission_classes([AllowAny])
def entity_permission_list(request):
    permissions = EntityPermission.objects.all()
    serializer = EntityPermissionSerializer(permissions, many=True)
    return Response(serializer.data)

@swagger_auto_schema(method='post', request_body=EntityPermissionSerializer, responses={201: EntityPermissionSerializer, 400: 'Bad Request'})
@api_view(['POST'])
@permission_classes([AllowAny])
@parser_classes([MultiPartParser, FormParser])
def entity_permission_create(request):
    serializer = EntityPermissionSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

@swagger_auto_schema(method='put', request_body=EntityPermissionSerializer, responses={200: EntityPermissionSerializer, 400: 'Bad Request', 404: 'Not Found'})
@api_view(['PUT'])
@permission_classes([AllowAny])
@parser_classes([MultiPartParser, FormParser])
def entity_permission_update(request, pk):
    permission_obj = get_object_or_404(EntityPermission, pk=pk)
    serializer = EntityPermissionSerializer(permission_obj, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)

@swagger_auto_schema(method='delete', responses={204: 'No Content', 404: 'Not Found'})
@api_view(['DELETE'])
@permission_classes([AllowAny])
def entity_permission_delete(request, pk):
    permission_obj = get_object_or_404(EntityPermission, pk=pk)
    permission_obj.delete()
    return Response({'message': 'Entity permission deleted successfully'}, status=204)

# ─── Permission CRUD ────────────────────────────────────────────────────────

@swagger_auto_schema(method='get', responses={200: PermissionSerializer(many=True)})
@api_view(['GET'])
@permission_classes([AllowAny])
def permission_list(request):
    permissions = Permission.objects.all()
    serializer = PermissionSerializer(permissions, many=True)
    return Response(serializer.data)

@swagger_auto_schema(method='post', request_body=PermissionSerializer, responses={201: PermissionSerializer, 400: 'Bad Request'})
@api_view(['POST'])
@permission_classes([AllowAny])
@parser_classes([MultiPartParser, FormParser])
def permission_create(request):
    serializer = PermissionSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

@swagger_auto_schema(method='put', request_body=PermissionSerializer, responses={200: PermissionSerializer, 400: 'Bad Request', 404: 'Not Found'})
@api_view(['PUT'])
@permission_classes([AllowAny])
@parser_classes([MultiPartParser, FormParser])
def permission_update(request, pk):
    permission_obj = get_object_or_404(Permission, pk=pk)
    serializer = PermissionSerializer(permission_obj, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)

@swagger_auto_schema(method='delete', responses={204: 'No Content', 404: 'Not Found'})
@api_view(['DELETE'])
@permission_classes([AllowAny])
def permission_delete(request, pk):
    permission_obj = get_object_or_404(Permission, pk=pk)
    permission_obj.delete()
    return Response({'message': 'Permission deleted successfully'}, status=204)
