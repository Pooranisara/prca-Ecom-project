import os
import django
import json
from rest_framework.test import APIRequestFactory, force_authenticate

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'prcaproject.settings')
django.setup()

from users.models import User
from product.views import product_create

def run_test():
    factory = APIRequestFactory()
    user = User.objects.get(id=2) # Manager
    
    # Simulate a POST request
    request = factory.post('/api/products/', {'name': 'Test Product', 'price': 100})
    force_authenticate(request, user=user)
    
    print(f"\n>>> RUNNING TEST AS USER: {user.email} (ID: {user.id})")
    response = product_create(request)
    print(f">>> RESPONSE STATUS: {response.status_code}")
    print(f">>> RESPONSE DATA: {response.data}")

if __name__ == "__main__":
    run_test()
