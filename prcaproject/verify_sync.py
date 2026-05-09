import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'prcaproject.settings')
django.setup()

from product.models import Product
from media.models import Media

def verify():
    print("--- Starting Verification ---")
    # Clean up any existing test products
    Product.objects.filter(product_name='Verification Test Product').delete()
    
    p = Product.objects.create(product_name='Verification Test Product', product_price=100)
    
    # 1. Test Initial Save with Image
    print("Saving product with test_image.png...")
    p.media = 'test_image.png'
    p.save()
    
    pm = Media.objects.filter(product=p).first()
    if pm:
        print(f"PASS: Media created automatically.")
        print(f"Details - ID: {pm.id}, Path: {pm.file_path}, Format: {pm.format}")
        if pm.format == 'png':
            print("PASS: Format correctly set to 'png'.")
        else:
            print(f"FAIL: Format is '{pm.format}', expected 'png'.")
    else:
        print("FAIL: Media not created.")
        p.delete()
        return

    # 2. Test Image Update
    print("\nUpdating product image to updated_image.jpg...")
    p.media = 'updated_image.jpg'
    p.save()
    
    pm.refresh_from_db()
    if pm.file_path.name == 'updated_image.jpg' and pm.format == 'jpg':
        print(f"PASS: Media updated automatically on image change.")
        print(f"Updated Details - Path: {pm.file_path}, Format: {pm.format}")
    else:
        print(f"FAIL: Media not updated correctly. Current path: {pm.file_path}, format: {pm.format}")

    # 3. Test Image Removal
    print("\nRemoving product image...")
    p.media = None
    p.save()
    
    pm_count = Media.objects.filter(product=p).count()
    if pm_count == 0:
        print("PASS: Media deleted when product image was removed.")
    else:
        print(f"FAIL: Media still exists ({pm_count}) after removing product image.")

    p.delete()
    print("\n--- Verification Finished & Cleaned up ---")

if __name__ == "__main__":
    verify()
