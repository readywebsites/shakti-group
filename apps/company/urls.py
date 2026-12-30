from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import CompanyOverviewView, CompanyProfileViewSet, LeadershipViewSet, MilestoneViewSet

router = DefaultRouter()
router.register(r"profile", CompanyProfileViewSet, basename="company-profile")
router.register(r"leadership", LeadershipViewSet, basename="company-leadership")
router.register(r"milestones", MilestoneViewSet, basename="company-milestones")

urlpatterns = [
    path("", CompanyOverviewView.as_view(), name="company-overview"),
    path("", include(router.urls)),
]
