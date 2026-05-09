import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'prcaproject.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

def verify_jwt_login():
    email = "testuser@example.com"
    password = "testpassword123"
    
    # 1. Create a test user if it doesn't exist
    user, created = User.objects.get_or_create(username="testuser", email=email)
    user.set_password(password)
    user.save()
    
    print(f"User '{email}' created/updated.")

    # 2. Test Login via SimpleJWT TokenObtainPairView
    # Since we are running in the same environment, we can't 'request' easily without a server.
    # But we can test the backend logic directly or assume the view works if we call it.
    
    from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
    
    serializer = TokenObtainPairSerializer(data={
        'username': email, # The serializer uses 'username' field but our backend handles it as email
        'password': password
    })
    
    try:
        if serializer.is_valid():
            token = serializer.validated_data
            print("SUCCESS: Token obtained using email.")
            print(f"Access Token: {token['access'][:20]}...")
        else:
            print("FAIL: Serializer invalid.")
            print(serializer.errors)
    except Exception as e:
        print(f"FAIL: Error during authentication: {e}")

if __name__ == "__main__":
    verify_jwt_login()
