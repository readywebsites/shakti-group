import csv
from django.http import HttpResponse
from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle

from .models import Enquiry
from .serializers import EnquiryAdminSerializer, EnquiryPublicSerializer


class EnquiryViewSet(viewsets.ModelViewSet):
    queryset = Enquiry.objects.all()
    filterset_fields = ["status", "interested_project"]
    search_fields = ["customer_name", "email", "phone", "interested_project", "message"]
    ordering_fields = ["created_at", "status"]

    def get_permissions(self):
        if self.action == "create":
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]

    def get_serializer_class(self):
        if self.action == "create":
            return EnquiryPublicSerializer
        return EnquiryAdminSerializer

    def get_throttles(self):
        if self.action == "create":
            self.throttle_scope = "enquiry_submit"
            return [ScopedRateThrottle()]
        return super().get_throttles()

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        enquiry = serializer.save()
        return Response(
            {"detail": "Thank you for your enquiry. Our team will contact you shortly.", "id": enquiry.id},
            status=status.HTTP_201_CREATED,
        )

    @action(detail=False, methods=["get"], url_path="export-csv")
    def export_csv(self, request):
        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = 'attachment; filename="shakti_enquiries.csv"'
        writer = csv.writer(response)
        writer.writerow(["ID", "Customer Name", "Email", "Phone", "Interested Project", "Message", "Status", "Created At"])
        for obj in self.filter_queryset(self.get_queryset()):
            writer.writerow([obj.id, obj.customer_name, obj.email, obj.phone, obj.interested_project, obj.message, obj.status, obj.created_at.isoformat()])
        return response
