import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'prcaproject.settings')
django.setup()

from media.models import Media, MediaType
from product.models import Product
from category.models import Category
from django.contrib.contenttypes.models import ContentType

def fix_media_links():
    print("--- Fixing Media Links ---")
    product_ct = ContentType.objects.get_for_model(Product)
    category_ct = ContentType.objects.get_for_model(Category)
    
    # Fix Product media
    products_fixed = Media.objects.filter(type=MediaType.PRODUCT, content_type__isnull=True).update(content_type=product_ct)
    print(f"Fixed {products_fixed} Product links.")
    
    # Fix Category media
    categories_fixed = Media.objects.filter(type=MediaType.CATEGORY, content_type__isnull=True).update(content_type=category_ct)
    print(f"Fixed {categories_fixed} Category links.")

if __name__ == "__main__":
    fix_media_links()
