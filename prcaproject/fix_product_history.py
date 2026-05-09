import os
import django
from django.db import connection

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'prcaproject.settings')
django.setup()

def fix_product_history():
    with connection.cursor() as cursor:
        print("Fixing product migration history...")
        # The correct column name is 'name'
        cursor.execute("""
            DELETE FROM django_migrations 
            WHERE app = 'product' 
            AND name IN (
                '0018_inventorylog', 
                '0019_alter_inventorylog_type', 
                '0020_inventorylog_balance_stock'
            )
        """)
        print("History fixed.")

if __name__ == "__main__":
    fix_product_history()
