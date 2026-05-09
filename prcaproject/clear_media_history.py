import os
import django
from django.db import connection

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'prcaproject.settings')
django.setup()

def clear_media_history():
    with connection.cursor() as cursor:
        print("Clearing media migration history...")
        cursor.execute("DELETE FROM django_migrations WHERE app = 'media'")
        print("History cleared.")

if __name__ == "__main__":
    clear_media_history()
