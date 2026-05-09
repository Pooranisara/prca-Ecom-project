from django.db import models
from django.conf import settings
from product.models import Product
from brands.models import BaseModel

class Cart(BaseModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='carts')
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Cart for {self.user.username} (Active: {self.is_active})"

class CartItem(BaseModel):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.product.product_name} in {self.cart.user.username}'s Cart"

    @property
    def total_price(self):
        return self.quantity * self.product.product_price
