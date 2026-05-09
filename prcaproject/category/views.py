from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, parser_classes, permission_classes, authentication_classes
from rest_framework.response import Response
from rest_framework import parsers
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from rest_framework_simplejwt.authentication import JWTAuthentication
from .models import Category
from .serializers import CategorySerializer
from permission.permissions import HasEntityPermission
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

# Define manual parameters for Swagger to handle image upload
image_param = openapi.Parameter(
    'image_upload', 
    openapi.IN_FORM, 
    description="Category image file", 
    type=openapi.TYPE_FILE, 
    required=False
)
name_param = openapi.Parameter('name', openapi.IN_FORM, type=openapi.TYPE_STRING, required=True)
description_param = openapi.Parameter('description', openapi.IN_FORM, type=openapi.TYPE_STRING, required=False)

@swagger_auto_schema(method='get', responses={200: CategorySerializer(many=True)})
@api_view(['GET'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
def category_list(request):
    if request.method == 'GET':
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)
category_list.entity_name = 'category'

@swagger_auto_schema(
    method='post', 
    manual_parameters=[name_param, description_param, image_param],
    responses={201: CategorySerializer, 400: 'Bad Request'}
)
@api_view(['POST'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
@parser_classes([parsers.MultiPartParser, parsers.FormParser])
def category_create(request):
    if request.method == 'POST':
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
category_create.entity_name = 'category'

@swagger_auto_schema(
    method='put', 
    manual_parameters=[name_param, description_param, image_param],
    responses={200: CategorySerializer, 400: 'Bad Request', 404: 'Not Found'}
)
@api_view(['PUT'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
@parser_classes([parsers.MultiPartParser, parsers.FormParser])
def update_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'PUT':
        serializer = CategorySerializer(category, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
update_category.entity_name = 'category'

@swagger_auto_schema(method='delete', responses={204: 'No Content', 404: 'Not Found'})
@api_view(['DELETE'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
def delete_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'DELETE':
        category.delete()
        return Response({'message': 'Deleted successfully'}, status=204)
delete_category.entity_name = 'category'