import uuid
import os
from django.db import models
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType

class MediaType(models.TextChoices):
    PRODUCT = 'PRODUCT', 'Product'
    CATEGORY = 'CATEGORY', 'Category'

class UserRole(models.TextChoices):
    CUSTOMER = 'CUSTOMER', 'Customer'
    ADMIN = 'ADMIN', 'Admin'
    MANAGER = 'MANAGER', 'Manager'

class Media(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Simple reference column (UUID)
    reference_id = models.UUIDField(db_column='reference_id', null=True, blank=True)
    
    file_path = models.FileField(upload_to='product_media_files/')
    format = models.CharField(max_length=50, blank=True, null=True)
    type = models.CharField(
        max_length=20, 
        choices=MediaType.choices, 
        default=MediaType.PRODUCT
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'media'

    def save(self, *args, **kwargs):
        if self.file_path:
            ext = os.path.splitext(self.file_path.name)[1].lower().replace('.', '')
            self.format = ext if ext else None
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.type}: {self.reference_id} - {self.file_path.name}"


from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender='product.Product')
def sync_product_media(sender, instance, created, **kwargs):
    if instance.media:
        media_record = Media.objects.filter(
            reference_id=instance.id, 
            type=MediaType.PRODUCT
        ).first()
        
        if media_record:
            if media_record.file_path != instance.media.name:
                media_record.file_path = instance.media.name
                media_record.save()
        else:
            Media.objects.create(
                reference_id=instance.id,
                file_path=instance.media.name,
                type=MediaType.PRODUCT
            )
    else:
        Media.objects.filter(
            reference_id=instance.id, 
            type=MediaType.PRODUCT
        ).delete()


# The Category media is now handled directly by the CategorySerializer 
# to keep the Category database table free of image columns.
@receiver(post_save, sender='category.Category')
def sync_category_media(sender, instance, created, **kwargs):
    pass


# ─── Product Image ───────────────────────────────────────────────────────────

class ProductImage(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product = models.ForeignKey(
        'product.Product',
        related_name="product_images",
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    media = models.ImageField(upload_to='product_media/', null=True, blank=True)

    def __str__(self):
        return f"Image for {self.product.product_name if self.product else 'No Product'}"
