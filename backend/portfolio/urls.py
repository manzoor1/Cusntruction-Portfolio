from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import EnquiryListCreate, ProjectViewSet, TeamList, ToolList, login, logout, stats, update_enquiry_status
router = DefaultRouter(); router.register("projects", ProjectViewSet, basename="project")
urlpatterns = [path("", include(router.urls)), path("team/", TeamList.as_view()), path("tools/", ToolList.as_view()), path("stats/", stats), path("enquiries/", EnquiryListCreate.as_view()), path("enquiries/<int:pk>/", update_enquiry_status), path("auth/login/", login), path("auth/logout/", logout)]
