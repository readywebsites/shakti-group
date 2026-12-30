from rest_framework import serializers
from .models import PageSEO


class PageSEOSerializer(serializers.ModelSerializer):
    class Meta:
        model = PageSEO
        fields = "__all__"
