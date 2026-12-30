from rest_framework import permissions, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView

from enquiries.models import Enquiry
from testimonials.models import Testimonial
from .models import Project
from .serializers import ProjectSerializer


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.prefetch_related("gallery_images").all()
    serializer_class = ProjectSerializer
    lookup_field = "slug"
    filterset_fields = ["status", "category", "region", "is_featured"]
    search_fields = ["name", "location", "category", "specifications"]
    ordering_fields = ["display_order", "created_at", "name"]

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]


class DashboardStatsView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        recent_enquiries = list(
            Enquiry.objects.order_by("-created_at")[:5].values(
                "id", "customer_name", "email", "phone", "interested_project", "status", "created_at"
            )
        )
        recent_projects = list(
            Project.objects.order_by("-updated_at")[:5].values(
                "id", "name", "slug", "status", "location", "updated_at"
            )
        )
        return Response(
            {
                "total_projects": Project.objects.count(),
                "completed_projects": Project.objects.filter(status=Project.Status.COMPLETED).count(),
                "ongoing_projects": Project.objects.filter(status=Project.Status.ONGOING).count(),
                "upcoming_projects": Project.objects.filter(status=Project.Status.UPCOMING).count(),
                "total_enquiries": Enquiry.objects.count(),
                "new_enquiries": Enquiry.objects.filter(status="New").count(),
                "total_testimonials": Testimonial.objects.count(),
                "recent_enquiries": recent_enquiries,
                "recent_project_updates": recent_projects,
            }
        )
