from django.contrib import admin
from .models import Role, UserRole, User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_at', 'delete_status')
    search_fields = ('title',)

@admin.register(UserRole)
class UserRoleAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'role', 'created_at')
    search_fields = ('user__username', 'role__title')
    list_filter = ('role', 'created_at')

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    # Display custom fields in the list view
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff')
    
    # Add custom fields to the edit/create forms
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Custom Profile Info', {'fields': ('phone_number', 'address')}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Custom Profile Info', {'fields': ('phone_number', 'address')}),
    )
