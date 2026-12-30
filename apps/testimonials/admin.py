from django.contrib import admin
from .models import Testimonial


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("customer_name", "designation", "rating", "is_active", "display_order")
    list_filter = ("is_active", "rating")
    search_fields = ("customer_name", "review")
