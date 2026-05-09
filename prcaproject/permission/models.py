from django.db import models
from django.conf import settings
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey
from brands.models import BaseModel

class Permission(BaseModel):
    title = models.CharField(max_length=255, unique=True)

    class Meta:
        db_table = 'permission'

    def __str__(self):
        return self.title

class PermissionType(models.TextChoices):
    READ = 'READ', 'Read'
    WRITE = 'WRITE', 'Write'
    BOTH = 'BOTH', 'Both'

class EntityName(models.TextChoices):
    ROLE = 'Role', 'Role'
    USER = 'User', 'User'

class EntityPermission(BaseModel):
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE, related_name='entities', db_column='permission_id', null=True, blank=True)
    
    permission_type = models.CharField(
        max_length=10,
        choices=PermissionType.choices,
        default=PermissionType.READ,
        null=True, blank=True
    )
    
    entity_id = models.UUIDField(null=True, blank=True)
    entity_name = models.CharField(
        max_length=255, 
        choices=EntityName.choices,
        default=EntityName.USER,
        null=True, blank=True
    )

    class Meta:
        db_table = 'entity_permission'
        unique_together = ('permission', 'entity_id', 'permission_type', 'entity_name')

    def __str__(self):
        return f"{self.permission.title} ({self.permission_type}) on {self.entity_name} (ID: {self.entity_id})"
