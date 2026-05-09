from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, parser_classes, authentication_classes, permission_classes
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from rest_framework_simplejwt.authentication import JWTAuthentication
from permission.permissions import HasEntityPermission
from .models import Cart, CartItem
from .serializers import CartSerializer, CartItemSerializer
from drf_yasg.utils import swagger_auto_schema

# ─── Cart CRUD ────────────────────────────────────────────────────────────────

@swagger_auto_schema(method='get', responses={200: CartSerializer(many=True)})
@api_view(['GET'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
def cart_list(request):
    carts = Cart.objects.all()
    serializer = CartSerializer(carts, many=True)
    return Response(serializer.data)
cart_list.entity_name = 'cart'

@swagger_auto_schema(method='post', request_body=CartSerializer, consumes=['multipart/form-data'], responses={201: CartSerializer})
@api_view(['POST'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
@parser_classes([MultiPartParser, FormParser])
def cart_create(request):
    serializer = CartSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
cart_create.entity_name = 'cart'

@swagger_auto_schema(method='put', request_body=CartSerializer, consumes=['multipart/form-data'], responses={200: CartSerializer})
@api_view(['PUT'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
@parser_classes([MultiPartParser, FormParser])
def cart_update(request, pk):
    cart = get_object_or_404(Cart, pk=pk)
    serializer = CartSerializer(cart, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
cart_update.entity_name = 'cart'

# ─── CartItem CRUD ──────────────────────────────────────────────────────────

@swagger_auto_schema(method='get', responses={200: CartItemSerializer(many=True)})
@api_view(['GET'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
def cart_item_list(request):
    items = CartItem.objects.all()
    serializer = CartItemSerializer(items, many=True)
    return Response(serializer.data)
cart_item_list.entity_name = 'cart'

@swagger_auto_schema(method='post', request_body=CartItemSerializer, consumes=['multipart/form-data'], responses={201: CartItemSerializer})
@api_view(['POST'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
@parser_classes([MultiPartParser, FormParser])
def cart_item_create(request):
    serializer = CartItemSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
cart_item_create.entity_name = 'cart'

@swagger_auto_schema(method='put', request_body=CartItemSerializer, consumes=['multipart/form-data'], responses={200: CartItemSerializer})
@api_view(['PUT'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
@parser_classes([MultiPartParser, FormParser])
def cart_item_update(request, pk):
    item = get_object_or_404(CartItem, pk=pk)
    serializer = CartItemSerializer(item, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
cart_item_update.entity_name = 'cart'
