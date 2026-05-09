from django.urls import path
from .views import (
    order_list, order_create, order_update,
    order_item_list, order_item_create,
    order_history_list, order_history_create
)

urlpatterns = [
    # Order URLs
    path('orders/', order_list, name='order-list'),
    path('orders/create/', order_create, name='order-create'),
    path('orders/update/<uuid:pk>/', order_update, name='order-update'),

    # OrderItem URLs
    path('order-items/', order_item_list, name='order-item-list'),
    path('order-items/create/', order_item_create, name='order-item-create'),

    # OrderHistory URLs
    path('order-history/', order_history_list, name='order-history-list'),
    path('order-history/create/', order_history_create, name='order-history-create'),
]
