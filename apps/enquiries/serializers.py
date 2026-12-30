import re
from rest_framework import serializers
from .models import Enquiry


class EnquiryPublicSerializer(serializers.ModelSerializer):
    # Honeypot field for spam protection
    website = serializers.CharField(required=False, allow_blank=True, write_only=True)

    class Meta:
        model = Enquiry
        fields = ("id", "customer_name", "email", "phone", "interested_project", "message", "website", "created_at")
        read_only_fields = ("id", "created_at")

    def validate_phone(self, value):
        cleaned = re.sub(r"[\s\-\+\(\)]", "", value)
        if not cleaned.isdigit() or len(cleaned) < 10:
            raise serializers.ValidationError("Please enter a valid 10+ digit phone number.")
        return value

    def validate(self, attrs):
        if attrs.pop("website", ""):
            raise serializers.ValidationError("Spam detected.")
        return attrs


class EnquiryAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enquiry
        fields = "__all__"
