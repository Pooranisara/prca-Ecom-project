from rest_framework import permissions
from django.db.models import Q
from .models import EntityPermission, PermissionType, EntityName

class HasEntityPermission(permissions.BasePermission):
    message = "Access Denied: You do not have the required permission for this action."
    
    """
    Simplified security logic:
    - entity_id = User ID
    - permission = Table Name (Product, Order, etc.)
    - permission_type = READ, WRITE, or BOTH
    """
    def has_permission(self, request, view):
        user = request.user
        # 1. Try to get name from view
        table_name = getattr(view, 'entity_name', None)
        
        # 2. Fallback: Try to get name from URL path
        if not table_name:
            path = request.path.lower()
            if 'products' in path:
                table_name = 'products'
            elif 'order' in path:
                table_name = 'order'
            elif 'users' in path:
                table_name = 'users'
            elif 'categor' in path: # Matches category or categories
                table_name = 'category'
            elif 'brand' in path:
                table_name = 'brands'
            elif 'cart' in path:
                table_name = 'cart'
            elif 'payment' in path:
                table_name = 'payment'
            elif 'weather' in path:
                table_name = 'weather'

        print(f"\n--- DEBUG: BROWSER REQUEST ---")
        print(f"URL Path: {request.path}")
        print(f"Logged in User ID: {user.id}")
        print(f"Is Superuser: {user.is_superuser}")
        print(f"Detected Table: '{table_name}'")
        
        if not user.is_authenticated:
            print("Access Denied: User not logged in")
            return False
            
        if not table_name:
            print("Access Denied: Could not identify Table Name")
            return False

        # 3. Determine required access type
        if request.method in permissions.SAFE_METHODS: # GET, HEAD, OPTIONS
            required_types = [PermissionType.READ, PermissionType.BOTH]
        else: # POST, PUT, PATCH, DELETE
            required_types = [PermissionType.WRITE, PermissionType.BOTH]
            
        print(f"Action Type: {required_types}")

        # 4. Final Check
        from users.models import UserRole
        user_role_ids = list(UserRole.objects.filter(user=user).values_list('role_id', flat=True))

        print(f"Checking DB for:")
        print(f" - User ID: {user.id}")
        print(f" - Role IDs: {user_role_ids}")
        print(f" - Table: '{table_name}'")
        print(f" - Types: {required_types}")

        result = EntityPermission.objects.filter(
            (Q(entity_name=EntityName.USER, entity_id=user.id) | 
             Q(entity_name=EntityName.ROLE, entity_id__in=user_role_ids)),
            (Q(permission__title=table_name) | Q(permission__isnull=True)),
            permission_type__in=required_types
        ).exists()
        
        print(f"DB Check Result: {'ALLOWED' if result else 'DENIED'}")
        print(f"-------------------------------\n")
        return result
