import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'prcaproject.settings')
django.setup()

from media.models import Media
from category.models import Category
from django.contrib.contenttypes.models import ContentType

def check_media():
    print("--- Checking Media Table ---")
    media_items = Media.objects.all()
    print(f"Total Media Items: {media_items.count()}")
    
    for m in media_items:
        print(f"ID: {m.id}")
        print(f"  Type: {m.type}")
        print(f"  Reference ID: {m.reference_id}")
        print(f"  Content Type: {m.content_type}")
        print(f"  Linked Object: {m.content_object}")
        print(f"  File: {m.file_path}")
        print("-" * 20)

if __name__ == "__main__":
    check_media()
