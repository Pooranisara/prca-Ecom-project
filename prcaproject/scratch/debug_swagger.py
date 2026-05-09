import os
import django
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'prcaproject.settings')
django.setup()

from drf_yasg.generators import OpenAPISchemaGenerator
from drf_yasg import openapi

def debug_swagger():
    try:
        print("Starting Swagger schema generation debug...")
        info = openapi.Info(title="Test", default_version='v1')
        generator = OpenAPISchemaGenerator(info)
        schema = generator.get_schema()
        print("SUCCESS: Schema generated without errors.")
    except Exception as e:
        print("FAILED: Error during schema generation:")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_swagger()
