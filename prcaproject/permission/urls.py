from django.urls import path
from . import views

urlpatterns = [
    # Permission APIs
    path('', views.permission_list, name='permission-list'),
    path('create/', views.permission_create, name='permission-create'),
    path('<uuid:pk>/', views.permission_update, name='permission-update'),
    path('<uuid:pk>/delete/', views.permission_delete, name='permission-delete'),

    # Entity Permission APIs
    path('entity/', views.entity_permission_list, name='entity-permission-list'),
    path('entity/create/', views.entity_permission_create, name='entity-permission-create'),
    path('entity/<uuid:pk>/', views.entity_permission_update, name='entity-permission-update'),
    path('entity/<uuid:pk>/delete/', views.entity_permission_delete, name='entity-permission-delete'),
]
