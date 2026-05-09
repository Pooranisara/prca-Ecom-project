import uuid
from django.db import models

# ─── Abstract Base Model ────────────────────────────────────────────────────

class BaseModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    created_by = models.UUIDField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    updated_by = models.UUIDField(null=True, blank=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    deleted_by = models.UUIDField(null=True, blank=True)
    delete_status = models.BooleanField(default=False, db_index=True)

    class Meta:
        abstract = True


class Brand(BaseModel):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    logo_text = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.name
