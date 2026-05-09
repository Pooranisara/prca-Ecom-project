from django.contrib import admin
from .models import PaymentDetail

@admin.register(PaymentDetail)
class PaymentDetailAdmin(admin.ModelAdmin):
    # Updated to match the new field names
    list_display = ('id', 'order', 'user', 'amount', 'currency', 'status', 'transaction_id', 'created_at')
    list_filter = ('status', 'created_at', 'payment_gateway', 'payment_method')
    search_fields = ('transaction_id', 'user__username', 'payment_gateway', 'order__id')
    readonly_fields = ('created_at', 'updated_at')
