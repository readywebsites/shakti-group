from rest_framework import serializers
from .models import Project, ProjectGalleryImage


class ProjectGalleryImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectGalleryImage
        fields = ("id", "image", "caption", "display_order")


class ProjectSerializer(serializers.ModelSerializer):
    gallery_images = ProjectGalleryImageSerializer(many=True, read_only=True)
    image = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = (
            "id",
            "name",
            "slug",
            "location",
            "region",
            "category",
            "status",
            "year",
            "short_description",
            "description",
            "featured_image",
            "featured_image_url",
            "image",
            "gallery_images",
            "specifications",
            "area",
            "units",
            "amenities",
            "possession_date",
            "is_featured",
            "display_order",
            "seo_title",
            "seo_description",
            "created_at",
            "updated_at",
        )

    def get_image(self, obj):
        if obj.featured_image:
            request = self.context.get("request")
            return request.build_absolute_uri(obj.featured_image.url) if request else obj.featured_image.url
        return obj.featured_image_url
