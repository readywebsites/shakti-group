from rest_framework import permissions, viewsets
from .models import PageSEO
from .serializers import PageSEOSerializer


class PageSEOViewSet(viewsets.ModelViewSet):
    queryset = PageSEO.objects.all()
    serializer_class = PageSEOSerializer
    lookup_field = "page_slug"

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]
