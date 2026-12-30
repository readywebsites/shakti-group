from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import PageSEOViewSet

router = DefaultRouter()
router.register(r"", PageSEOViewSet, basename="page-seo")

urlpatterns = [
    path("", include(router.urls)),
]
