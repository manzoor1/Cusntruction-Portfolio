from django.contrib import admin
from .models import Enquiry, Project, TeamRole, Tool
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "location", "capacity_mw", "status", "is_approved", "is_seed")
    list_filter = ("status", "is_approved", "is_seed")
    search_fields = ("title", "location", "client")
    readonly_fields = ("created_at",)
    def has_delete_permission(self, request, obj=None):
        if obj and obj.is_seed: return False
        return super().has_delete_permission(request, obj)
admin.site.register(TeamRole)
admin.site.register(Tool)
@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "status", "created_at")
    list_filter = ("status",)
    readonly_fields = ("name", "phone", "message", "created_at")
