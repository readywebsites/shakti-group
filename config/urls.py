from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/auth/", include("accounts.urls")),
    path("api/v1/dashboard/", include("projects.dashboard_urls")),
    path("api/v1/projects/", include("projects.urls")),
    path("api/v1/enquiries/", include("enquiries.urls")),
    path("api/v1/testimonials/", include("testimonials.urls")),
    path("api/v1/company/", include("company.urls")),
    path("api/v1/media/", include("media_library.urls")),
    path("api/v1/seo/", include("seo.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
