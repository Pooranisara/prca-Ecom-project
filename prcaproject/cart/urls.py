from django.urls import path
from .views import (
    cart_list, cart_create, cart_update,
    cart_item_list, cart_item_create, cart_item_update
)

urlpatterns = [
    # Cart URLs
    path('carts/', cart_list, name='cart-list'),
    path('carts/create/', cart_create, name='cart-create'),
    path('carts/update/<uuid:pk>/', cart_update, name='cart-update'),

    # CartItem URLs
    path('cart-items/', cart_item_list, name='cart-item-list'),
    path('cart-items/create/', cart_item_create, name='cart-item-create'),
    path('cart-items/update/<uuid:pk>/', cart_item_update, name='cart-item-update'),
]
