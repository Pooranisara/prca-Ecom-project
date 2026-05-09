from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.response import Response
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from rest_framework_simplejwt.authentication import JWTAuthentication
from .models import Brand
from .serializers import BrandSerializer
from permission.permissions import HasEntityPermission
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

@swagger_auto_schema(method='get', responses={200: BrandSerializer(many=True)})
@api_view(['GET'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
def brand_list(request):
    if request.method == 'GET':
        brands = Brand.objects.all()
        serializer = BrandSerializer(brands, many=True)
        return Response(serializer.data)
brand_list.entity_name = 'brands'

@swagger_auto_schema(method='post', request_body=BrandSerializer, responses={201: BrandSerializer, 400: 'Bad Request'})
@api_view(['POST'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
def brand_create(request):
    if request.method == 'POST':
        serializer = BrandSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
        return Response(serializer.errors, status=400)
brand_create.entity_name = 'brands'

@swagger_auto_schema(method='put', request_body=BrandSerializer, responses={200: BrandSerializer, 400: 'Bad Request', 404: 'Not Found'})
@api_view(['PUT'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
def update_brand(request, pk):
    brand = get_object_or_404(Brand, pk=pk)
    if request.method == 'PUT':
        serializer = BrandSerializer(brand, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
update_brand.entity_name = 'brands'

@swagger_auto_schema(method='delete', responses={204: 'No Content', 404: 'Not Found'})
@api_view(['DELETE'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
def delete_brand(request, pk):
    brand = get_object_or_404(Brand, pk=pk)
    if request.method == 'DELETE':
        brand.delete()
        return Response({'message': 'Deleted successfully'}, status=204)
delete_brand.entity_name = 'brands'