from django.db.models import Sum
from django.contrib.auth import authenticate
from django.shortcuts import get_object_or_404
from rest_framework import generics, status, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.authtoken.models import Token
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Enquiry, Project, TeamRole, Tool
from .serializers import EnquirySerializer, ProjectSerializer, TeamRoleSerializer, ToolSerializer
class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    parser_classes = [MultiPartParser, FormParser, JSONParser]
    def get_permissions(self): return [AllowAny()] if self.action in ["list", "retrieve"] else [IsAdminUser()]
    def get_queryset(self):
        projects = Project.objects.all() if self.request.user.is_staff else Project.objects.filter(is_approved=True)
        return projects.order_by("is_seed", "-created_at")
    def perform_create(self, serializer): serializer.save(is_seed=False)
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        if instance.is_seed: return Response({"detail": "Seed projects cannot be removed."}, status=status.HTTP_403_FORBIDDEN)
        return super().destroy(request, *args, **kwargs)
class TeamList(generics.ListAPIView):
    queryset = TeamRole.objects.all(); serializer_class = TeamRoleSerializer
class ToolList(generics.ListAPIView):
    queryset = Tool.objects.all(); serializer_class = ToolSerializer
@api_view(["GET"])
def stats(request):
    projects = Project.objects.filter(is_approved=True)
    states = {p.location.split(",")[-1].strip() for p in projects if p.location}
    return Response({"total_mw": projects.aggregate(value=Sum("capacity_mw"))["value"] or 0, "project_count": projects.count(), "team_total": sum(TeamRole.objects.values_list("count", flat=True)), "states_count": len(states)})
@api_view(["POST"])
@permission_classes([AllowAny])
def login(request):
    user = authenticate(request, username=request.data.get("username", ""), password=request.data.get("password", ""))
    if not user or not user.is_active or not user.is_staff:
        return Response({"detail": "Invalid credentials or administrator access is not enabled."}, status=status.HTTP_401_UNAUTHORIZED)
    token, _ = Token.objects.get_or_create(user=user)
    return Response({"token": token.key, "username": user.get_username()})

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def logout(request):
    if request.auth: request.auth.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)

class EnquiryListCreate(APIView):
    def get_permissions(self):
        return [AllowAny()] if self.request.method == "POST" else [IsAdminUser()]
    def get(self, request):
        enquiries = Enquiry.objects.order_by("-created_at")
        return Response(EnquirySerializer(enquiries, many=True).data)
    def post(self, request):
        serializer = EnquirySerializer(data=request.data); serializer.is_valid(raise_exception=True); serializer.save()
        return Response({"detail": "Enquiry received."}, status=status.HTTP_201_CREATED)

@api_view(["PATCH"])
@permission_classes([IsAdminUser])
def update_enquiry_status(request, pk):
    enquiry = get_object_or_404(Enquiry, pk=pk)
    new_status = request.data.get("status")
    if new_status not in Enquiry.Status.values:
        return Response({"detail": "Status must be New or Contacted."}, status=status.HTTP_400_BAD_REQUEST)
    enquiry.status = new_status
    enquiry.save(update_fields=["status"])
    return Response(EnquirySerializer(enquiry).data)
