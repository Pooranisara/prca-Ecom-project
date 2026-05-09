import os
import django

# 1. Setup Django environment first
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'prcaproject.settings')
django.setup()

# 2. Now imports that use Django models
from django.core.files.base import ContentFile
from django.contrib.contenttypes.models import ContentType
from category.models import Category
from media.models import Media, MediaType

def verify_category_sync():
    print("--- Starting Category Media Sync Verification ---")
    # Clean up
    Category.objects.filter(name="Verification Category").delete()
    
    # Create category with a dummy image
    print("Creating category with dummy image...")
    c = Category(name="Verification Category")
    c.image.save('cat_test.png', ContentFile(b'dummy content'), save=True)
    
    # Check Media table
    content_type = ContentType.objects.get_for_model(Category)
    m = Media.objects.filter(
        content_type=content_type, 
        reference_id=c.id, 
        type=MediaType.CATEGORY
    ).first()
    
    if m:
        print(f"PASS: Media record created for Category via Generic FK.")
        print(f"Details - ID: {m.id}, Reference UUID: {m.reference_id}, Type: {m.type}")
    else:
        print("FAIL: No Media record found for Category.")
    
    # Cleanup
    c.delete()
    print("--- Verification Finished ---")

if __name__ == "__main__":
    verify_category_sync()
