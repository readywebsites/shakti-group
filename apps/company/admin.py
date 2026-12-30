from django.contrib import admin
from .models import CompanyMilestone, CompanyProfile, LeadershipProfile

admin.site.register(CompanyProfile)
admin.site.register(LeadershipProfile)
admin.site.register(CompanyMilestone)
