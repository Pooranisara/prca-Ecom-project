import os
import django
import json
from django.test import Client
from django.urls import reverse

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'prcaproject.settings')
django.setup()

from django.conf import settings
if 'testserver' not in settings.ALLOWED_HOSTS:
    settings.ALLOWED_HOSTS.append('testserver')

from product.models import Product, Inventory

def verify_inventory_crud():
    print("--- Starting Inventory CRUD Verification ---")
    client = Client()
    
    # 1. Setup - Create a test product
    product = Product.objects.create(product_name="Inventory Test Product", product_price=500)
    product_id = str(product.id)
    print(f"Created test product: {product_id}")

    # 2. Create Inventory
    create_url = reverse('inventory-create')
    inventory_data = {
        "product": product_id,
        "stock_in_hub": 10,
        "Total_stock": 100
    }
    response = client.post(create_url, data=json.dumps(inventory_data), content_type='application/json')
    print(f"Create response: {response.status_code}")
    if response.status_code == 201:
        print("PASS: Inventory created successfully.")
        inventory_id = response.json()['id']
    else:
        print(f"FAIL: {response.json()}")
        return

    # 3. Read Inventory List
    list_url = reverse('inventory-list')
    response = client.get(list_url)
    print(f"List response: {response.status_code}")
    if response.status_code == 200 and len(response.json()) > 0:
        print("PASS: Inventory list retrieved.")
    else:
        print("FAIL: Inventory list empty or failed.")

    # 4. Update Inventory
    update_url = reverse('inventory-update', kwargs={'pk': inventory_id})
    update_data = {
        "product": product_id,
        "stock_in_hub": 25,
        "Total_stock": 150
    }
    response = client.put(update_url, data=json.dumps(update_data), content_type='application/json')
    print(f"Update response: {response.status_code}")
    if response.status_code == 200:
        print("PASS: Inventory updated successfully.")
        if response.json()['stock_in_hub'] == 25:
            print("PASS: Stock updated correctly.")
    else:
        print(f"FAIL: {response.json()}")

    # 5. Delete Inventory
    delete_url = reverse('inventory-delete', kwargs={'pk': inventory_id})
    response = client.delete(delete_url)
    print(f"Delete response: {response.status_code}")
    if response.status_code == 204:
        print("PASS: Inventory deleted successfully.")
    else:
        print("FAIL: Delete failed.")

    # Cleanup
    product.delete()
    print("--- Verification Finished ---")

if __name__ == "__main__":
    verify_inventory_crud()
