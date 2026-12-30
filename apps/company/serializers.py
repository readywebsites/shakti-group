from rest_framework import serializers
from .models import CompanyMilestone, CompanyProfile, LeadershipProfile


class LeadershipProfileSerializer(serializers.ModelSerializer):
    photo = serializers.SerializerMethodField()

    class Meta:
        model = LeadershipProfile
        fields = ("id", "name", "role", "bio", "image", "image_url", "photo", "display_order")

    def get_photo(self, obj):
        if obj.image:
            request = self.context.get("request")
            return request.build_absolute_uri(obj.image.url) if request else obj.image.url
        return obj.image_url


class CompanyMilestoneSerializer(serializers.ModelSerializer):
    class Meta:
        model = CompanyMilestone
        fields = "__all__"


class CompanyProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CompanyProfile
        fields = "__all__"
