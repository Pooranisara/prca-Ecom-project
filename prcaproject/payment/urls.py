from django.urls import path
from .views import payment_list, payment_create, payment_update

urlpatterns = [
    path('payments/', payment_list, name='payment-list'),
    path('payments/create/', payment_create, name='payment-create'),
    path('payments/update/<uuid:pk>/', payment_update, name='payment-update'),
]
