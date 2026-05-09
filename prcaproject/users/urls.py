from django.urls import path
from . import views

urlpatterns = [
    # UserRole APIs
    path('user-roles/', views.user_role_list, name='user-role-list'),
    path('user-roles/create/', views.user_role_create, name='user-role-create'),
    path('user-roles/<uuid:pk>/', views.user_role_update, name='user-role-update'),
    path('user-roles/<uuid:pk>/delete/', views.user_role_delete, name='user-role-delete'),

    # Role APIs
    path('roles/', views.role_list, name='role-list'),
    path('roles/create/', views.role_create, name='role-create'),
    path('roles/<uuid:pk>/', views.role_update, name='role-update'),
    path('roles/<uuid:pk>/delete/', views.role_delete, name='role-delete'),

    # User APIs
    path('', views.user_list, name='user-list'),
    path('register/', views.user_create, name='user-register'),
    path('<int:pk>/profile/', views.user_detail, name='user-detail'),
    path('<int:pk>/', views.user_update, name='user-update'),
    path('<int:pk>/delete/', views.user_delete, name='user-delete'),
]
