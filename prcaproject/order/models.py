from django.db import models
from django.conf import settings
from product.models import Product
from brands.models import BaseModel

class OrderStatus(models.TextChoices):
    PENDING = 'PENDING', 'Pending'
    CONFIRMED = 'CONFIRMED', 'Confirmed'
    SHIPPED = 'SHIPPED', 'Shipped'
    DELIVERED = 'DELIVERED', 'Delivered'
    CANCELLED = 'CANCELLED', 'Cancelled'

class PaymentStatus(models.TextChoices):
    PENDING = 'PENDING', 'Pending'
    PAID = 'PAID', 'Paid'
    FAILED = 'FAILED', 'Failed'

class Order(BaseModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='orders')
    cart_id = models.UUIDField(null=True, blank=True) # ID of the cart this order was created from
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=20,
        choices=OrderStatus.choices,
        default=OrderStatus.PENDING
    )
    payment_status = models.CharField(
        max_length=20,
        choices=PaymentStatus.choices,
        default=PaymentStatus.PENDING
    )
    shipping_address = models.TextField()
    billing_address = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Order {self.id} - {self.user.username}"

class OrderItem(BaseModel):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2) # Price at time of purchase
    total_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.quantity} x {self.product.product_name} (Order {self.order.id})"

    def save(self, *args, **kwargs):
        # Calculate total price for this item
        self.total_price = self.price * self.quantity
        super().save(*args, **kwargs)
        
        # After saving, update the main Order's total_amount
        # We fetch all items for this order and sum them up
        total = sum(item.total_price for item in self.order.items.all())
        self.order.total_amount = total
        self.order.save()

class OrderHistory(BaseModel):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='history')
    status = models.CharField(max_length=20, choices=OrderStatus.choices)
    changed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    remarks = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"History for Order {self.order.id} - {self.status}"

from django.db.models.signals import post_save
from django.dispatch import receiver
from cart.models import Cart, CartItem

@receiver(post_save, sender=OrderHistory)
def clear_cart_on_order_confirm(sender, instance, created, **kwargs):
    if created:
        # Get the user from the order
        user = instance.order.user
        
        # Find the active cart for this user
        active_cart = Cart.objects.filter(user=user, is_active=True).first()
        
        if active_cart:
            # 1. Update the order with the cart ID if missing
            if not instance.order.cart_id:
                instance.order.cart_id = active_cart.id
                instance.order.save()
            
            # 2. Empty the cart (delete items)
            active_cart.items.all().delete()
            
            # 3. Mark the cart as inactive
            active_cart.is_active = False
            active_cart.save()
