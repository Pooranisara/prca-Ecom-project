from django.db import models
import uuid
import os
from django.contrib.auth import get_user_model
from brands.models import Brand, BaseModel
from category.models import Category

User = get_user_model()


def get_product_media_path(instance, filename):
    return f'product_media/{instance.id}/{filename}'


# ─── Product ─────────────────────────────────────────────────────────────────

class Product(BaseModel):
    product_name = models.CharField(max_length=100)
    product_price = models.IntegerField(default=0)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)
    Discription = models.CharField(max_length=100, null=True, blank=True)
    media = models.ImageField(upload_to=get_product_media_path, null=True, blank=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    parent = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='children'
    )
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="created_products")



    def __str__(self):
        return self.product_name


# ─── Inventory ───────────────────────────────────────────────────────────────

class Inventory(BaseModel):
    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        related_name="inventory"
    )
    stock_in_hub = models.IntegerField(default=0)
    Total_stock = models.IntegerField(default=0)

    def __str__(self):
        return str(self.product)

class InventoryLog(BaseModel):
    TYPE_CHOICES = (
        ("ADD", "ADD"),
        ("REMOVE", "REMOVE"),
        ("SOLD", "SOLD"),
    )

    product = models.ForeignKey(
        "Product",
        on_delete=models.CASCADE,
        related_name="inventory_logs"
    )

    stock = models.IntegerField()
    balance_stock = models.IntegerField(null=True, blank=True)

    type = models.CharField(
        max_length=10,
        choices=TYPE_CHOICES
    )

    def __str__(self):
        return f"{self.product} - {self.type}"

from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=InventoryLog)
def update_inventory_on_log(sender, instance, created, **kwargs):
    if created:
        inventory, _ = Inventory.objects.get_or_create(product=instance.product)
        
        if instance.type == "ADD":
            # HARD LIMIT of 100
            MAX_LIMIT = 100
            if (inventory.Total_stock + instance.stock) > MAX_LIMIT:
                raise ValueError(f"Adding {instance.stock} items would exceed the maximum allowed stock of {MAX_LIMIT}.")
            
            inventory.Total_stock += instance.stock
            inventory.stock_in_hub += instance.stock
        elif instance.type in ["REMOVE", "SOLD"]:
            inventory.Total_stock -= instance.stock
            inventory.stock_in_hub -= instance.stock
            
        inventory.save()
        
        # Save the current total stock as the balance in the log
        # Use .update() to avoid recursive loops in post_save
        sender.objects.filter(pk=instance.pk).update(balance_stock=inventory.Total_stock)



