from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, permission_classes, parser_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.parsers import MultiPartParser, FormParser
from django.contrib.auth.models import User
from .models import Role, UserRole
from .serializers import UserSerializer, RoleSerializer, UserRoleSerializer
from drf_yasg.utils import swagger_auto_schema
from permission.permissions import HasEntityPermission

# ─── UserRole CRUD ──────────────────────────────────────────────────────────

@swagger_auto_schema(method='get', responses={200: UserRoleSerializer(many=True)})
@api_view(['GET'])
@permission_classes([AllowAny])
def user_role_list(request):
    user_roles = UserRole.objects.all()
    serializer = UserRoleSerializer(user_roles, many=True)
    return Response(serializer.data)

@swagger_auto_schema(method='post', request_body=UserRoleSerializer, responses={201: UserRoleSerializer, 400: 'Bad Request'})
@api_view(['POST'])
@permission_classes([AllowAny])
@parser_classes([MultiPartParser, FormParser])
def user_role_create(request):
    serializer = UserRoleSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

@swagger_auto_schema(method='put', request_body=UserRoleSerializer, responses={200: UserRoleSerializer, 400: 'Bad Request', 404: 'Not Found'})
@api_view(['PUT'])
@permission_classes([AllowAny])
@parser_classes([MultiPartParser, FormParser])
def user_role_update(request, pk):
    user_role = get_object_or_404(UserRole, pk=pk)
    serializer = UserRoleSerializer(user_role, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)

@swagger_auto_schema(method='delete', responses={204: 'No Content', 404: 'Not Found'})
@api_view(['DELETE'])
@permission_classes([AllowAny])
def user_role_delete(request, pk):
    user_role = get_object_or_404(UserRole, pk=pk)
    user_role.delete()
    return Response({'message': 'User role deleted successfully'}, status=204)

# ─── Role CRUD ──────────────────────────────────────────────────────────────

@swagger_auto_schema(method='get', responses={200: RoleSerializer(many=True)})
@api_view(['GET'])
@permission_classes([AllowAny])
def role_list(request):
    roles = Role.objects.all()
    serializer = RoleSerializer(roles, many=True)
    return Response(serializer.data)

@swagger_auto_schema(method='post', request_body=RoleSerializer, responses={201: RoleSerializer, 400: 'Bad Request'})
@api_view(['POST'])
@permission_classes([AllowAny])
@parser_classes([MultiPartParser, FormParser])
def role_create(request):
    serializer = RoleSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

@swagger_auto_schema(method='put', request_body=RoleSerializer, responses={200: RoleSerializer, 400: 'Bad Request', 404: 'Not Found'})
@api_view(['PUT'])
@permission_classes([AllowAny])
@parser_classes([MultiPartParser, FormParser])
def role_update(request, pk):
    role = get_object_or_404(Role, pk=pk)
    serializer = RoleSerializer(role, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)

@swagger_auto_schema(method='delete', responses={204: 'No Content', 404: 'Not Found'})
@api_view(['DELETE'])
@permission_classes([AllowAny])
def role_delete(request, pk):
    role = get_object_or_404(Role, pk=pk)
    role.delete()
    return Response({'message': 'Role deleted successfully'}, status=204)

# ─── User CRUD ──────────────────────────────────────────────────────────────

@swagger_auto_schema(method='get', responses={200: UserSerializer(many=True)})
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_list(request):
    """List all users (Search by email/name)"""
    users = User.objects.all().select_related('details')
    serializer = UserSerializer(users, many=True)
    return Response(serializer.data)

@swagger_auto_schema(method='post', request_body=UserSerializer, responses={201: UserSerializer, 400: 'Bad Request'})
@api_view(['POST'])
@permission_classes([AllowAny])
@parser_classes([MultiPartParser, FormParser])
def user_create(request):
    """Register a new user with details"""
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

@swagger_auto_schema(method='get', responses={200: UserSerializer()})
@api_view(['GET'])
@permission_classes([HasEntityPermission])
def user_detail(request, pk):
    """Get details of a specific user"""
    user = get_object_or_404(User, pk=pk)
    serializer = UserSerializer(user)
    return Response(serializer.data)

user_detail.entity_name = 'User'

@swagger_auto_schema(method='put', request_body=UserSerializer, responses={200: UserSerializer, 400: 'Bad Request', 404: 'Not Found'})
@api_view(['PUT'])
@permission_classes([HasEntityPermission])
@parser_classes([MultiPartParser, FormParser])
def user_update(request, pk):
    """Update user account and details"""
    user = get_object_or_404(User, pk=pk)
    serializer = UserSerializer(user, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)

user_update.entity_name = 'User'

@swagger_auto_schema(method='delete', responses={204: 'No Content', 404: 'Not Found'})
@api_view(['DELETE'])
@permission_classes([HasEntityPermission])
def user_delete(request, pk):
    """Delete a user account"""
    user = get_object_or_404(User, pk=pk)
    user.delete()
    return Response({'message': 'User deleted successfully'}, status=204)

user_delete.entity_name = 'User'
