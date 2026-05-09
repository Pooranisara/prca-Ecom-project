import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'prcaproject.settings')
django.setup()

from users.serializers import UserSerializer
from django.contrib.auth.models import User

def verify_user_crud():
    print("--- Starting User CRUD Verification ---")
    data = {
        "username": "api_test_user",
        "email": "api_test@example.com",
        "password": "valid_password_123",
        "details": {
            "name": "API Test User",
            "phone_number": "9998887776",
            "address": "123 API St"
        }
    }
    
    # Cleanup
    User.objects.filter(username="api_test_user").delete()
    
    serializer = UserSerializer(data=data)
    if serializer.is_valid():
        user = serializer.save()
        print(f"SUCCESS: User '{user.username}' created with nested details.")
        print(f"Details Name: {user.details.name}")
        print(f"Details Phone: {user.details.phone_number}")
    else:
        print("FAIL: Serializer validation errors:")
        print(serializer.errors)

if __name__ == "__main__":
    verify_user_crud()
