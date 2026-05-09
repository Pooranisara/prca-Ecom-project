import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser
from brands.models import BaseModel

class Role(BaseModel):
    # Abstract role definitions
    ADMIN = "ADMIN"
    MANAGER = "MANAGER"
    CUSTOMER = "CUSTOMER"

    ROLE_CHOICES = (
        (ADMIN, "Admin"),
        (MANAGER, "Manager"),
        (CUSTOMER, "Customer"),
    )

    title = models.CharField(max_length=100, choices=ROLE_CHOICES, unique=True)

    class Meta:
        db_table = 'role'

    def __str__(self):
        return self.title

class User(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    phone_number = models.CharField(max_length=15, unique=True, null=True, blank=True)
    address = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.username

class UserRole(BaseModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_roles')
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name='role_users')

    class Meta:
        db_table = 'user_role'
        unique_together = ('user', 'role')

    def __str__(self):
        return f"{self.user.username} - {self.role.title}"
