from rest_framework import permissions, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import CompanyMilestone, CompanyProfile, LeadershipProfile
from .serializers import CompanyMilestoneSerializer, CompanyProfileSerializer, LeadershipProfileSerializer


class CompanyOverviewView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        profile = CompanyProfile.objects.first()
        leadership = LeadershipProfile.objects.all()
        milestones = CompanyMilestone.objects.all()
        return Response(
            {
                "profile": CompanyProfileSerializer(profile).data if profile else None,
                "leadership": LeadershipProfileSerializer(leadership, many=True, context={"request": request}).data,
                "milestones": CompanyMilestoneSerializer(milestones, many=True).data,
            }
        )


class CompanyProfileViewSet(viewsets.ModelViewSet):
    queryset = CompanyProfile.objects.all()
    serializer_class = CompanyProfileSerializer
    permission_classes = [permissions.IsAdminUser]


class LeadershipViewSet(viewsets.ModelViewSet):
    queryset = LeadershipProfile.objects.all()
    serializer_class = LeadershipProfileSerializer

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]


class MilestoneViewSet(viewsets.ModelViewSet):
    queryset = CompanyMilestone.objects.all()
    serializer_class = CompanyMilestoneSerializer

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]
