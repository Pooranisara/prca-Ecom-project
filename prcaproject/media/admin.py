from django.contrib import admin
from .models import Media

@admin.register(Media)
class MediaAdmin(admin.ModelAdmin):
    list_display = ['id', 'type', 'reference_id', 'file_path', 'format', 'created_at']
    search_fields = ['reference_id', 'format', 'type']
    list_filter = ['type', 'format', 'created_at']
    readonly_fields = ['format', 'created_at']
