from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, parser_classes, permission_classes, authentication_classes
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from rest_framework_simplejwt.authentication import JWTAuthentication
from permission.permissions import HasEntityPermission
from .models import Order, OrderItem, OrderHistory
from .serializers import OrderSerializer, OrderItemSerializer, OrderHistorySerializer
from drf_yasg.utils import swagger_auto_schema

@swagger_auto_schema(method='get', responses={200: OrderSerializer(many=True)})
@api_view(['GET'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
def order_list(request):
    # Only see your own orders unless you are an admin
    if request.user.is_staff:
        orders = Order.objects.all()
    else:
        orders = Order.objects.filter(user=request.user)
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)
order_list.entity_name = 'order'

@swagger_auto_schema(method='post', request_body=OrderSerializer, consumes=['multipart/form-data'], responses={201: OrderSerializer})
@api_view(['POST'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
@parser_classes([MultiPartParser, FormParser])
def order_create(request):
    serializer = OrderSerializer(data=request.data)
    if serializer.is_valid():
        # Automatically assign the user from the JWT token
        serializer.save(user=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
order_create.entity_name = 'order'

@swagger_auto_schema(method='put', request_body=OrderSerializer, consumes=['multipart/form-data'], responses={200: OrderSerializer})
@api_view(['PUT'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
@parser_classes([MultiPartParser, FormParser])
def order_update(request, pk):
    order = get_object_or_404(Order, pk=pk)
    serializer = OrderSerializer(order, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
order_update.entity_name = 'order'

# ─── OrderItem CRUD ─────────────────────────────────────────────────────────

@swagger_auto_schema(method='get', responses={200: OrderItemSerializer(many=True)})
@api_view(['GET'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
def order_item_list(request):
    items = OrderItem.objects.all()
    serializer = OrderItemSerializer(items, many=True)
    return Response(serializer.data)
order_item_list.entity_name = 'order'

@swagger_auto_schema(method='post', request_body=OrderItemSerializer, consumes=['multipart/form-data'], responses={201: OrderItemSerializer})
@api_view(['POST'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
@parser_classes([MultiPartParser, FormParser])
def order_item_create(request):
    serializer = OrderItemSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
order_item_create.entity_name = 'order'

# ─── OrderHistory CRUD ──────────────────────────────────────────────────────

@swagger_auto_schema(method='get', responses={200: OrderHistorySerializer(many=True)})
@api_view(['GET'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
def order_history_list(request):
    history = OrderHistory.objects.all()
    serializer = OrderHistorySerializer(history, many=True)
    return Response(serializer.data)
order_history_list.entity_name = 'order'

@swagger_auto_schema(method='post', request_body=OrderHistorySerializer, consumes=['multipart/form-data'], responses={201: OrderHistorySerializer})
@api_view(['POST'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
@parser_classes([MultiPartParser, FormParser])
def order_history_create(request):
    serializer = OrderHistorySerializer(data=request.data)
    if serializer.is_valid():
        # Automatically assign the person who changed the status from JWT token
        serializer.save(changed_by=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
order_history_create.entity_name = 'order'
