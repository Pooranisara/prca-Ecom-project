from rest_framework import serializers
from category.models import Category
from media.models import Media, MediaType
from django.contrib.contenttypes.models import ContentType

class CategorySerializer(serializers.ModelSerializer):
    # This field exists ONLY in the API (Swagger/Postman), NOT in the database.
    image_upload = serializers.ImageField(write_only=True, required=False)

    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'image_upload']

    def handle_image_upload(self, category_instance, image_file):
        if image_file:
            # Create or Update Media record using simple reference_id and type
            Media.objects.update_or_create(
                reference_id=category_instance.id,
                type=MediaType.CATEGORY,
                defaults={'file_path': image_file}
            )

    def create(self, validated_data):
        image_file = validated_data.pop('image_upload', None)
        category = super().create(validated_data)
        self.handle_image_upload(category, image_file)
        return category

    def update(self, instance, validated_data):
        image_file = validated_data.pop('image_upload', None)
        category = super().update(instance, validated_data)
        self.handle_image_upload(category, image_file)
        return category
