from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, parser_classes, authentication_classes, permission_classes
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from rest_framework_simplejwt.authentication import JWTAuthentication
from permission.permissions import HasEntityPermission
from .models import PaymentDetail
from .serializers import PaymentDetailSerializer
from drf_yasg.utils import swagger_auto_schema

@swagger_auto_schema(method='get', responses={200: PaymentDetailSerializer(many=True)})
@api_view(['GET'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
def payment_list(request):
    payments = PaymentDetail.objects.all()
    serializer = PaymentDetailSerializer(payments, many=True)
    return Response(serializer.data)
payment_list.entity_name = 'payment'

@swagger_auto_schema(method='post', request_body=PaymentDetailSerializer, consumes=['multipart/form-data'], responses={201: PaymentDetailSerializer})
@api_view(['POST'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
@parser_classes([MultiPartParser, FormParser])
def payment_create(request):
    serializer = PaymentDetailSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
payment_create.entity_name = 'payment'

@swagger_auto_schema(method='put', request_body=PaymentDetailSerializer, consumes=['multipart/form-data'], responses={200: PaymentDetailSerializer})
@api_view(['PUT'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
@parser_classes([MultiPartParser, FormParser])
def payment_update(request, pk):
    payment = get_object_or_404(PaymentDetail, pk=pk)
    serializer = PaymentDetailSerializer(payment, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
payment_update.entity_name = 'payment'
