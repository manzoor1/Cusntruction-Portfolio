from rest_framework import serializers
from .models import Enquiry, Project, TeamRole, Tool
class ProjectSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(required=False, allow_null=True)
    class Meta:
        model = Project
        fields = ["id", "title", "location", "capacity_mw", "status", "work_done", "client", "image", "is_seed", "is_approved", "created_at"]
        read_only_fields = ["id", "is_seed", "created_at"]
    def get_fields(self):
        fields = super().get_fields()
        request = self.context.get("request")
        if not request or not request.user.is_staff: fields["is_approved"].read_only = True
        return fields
    def validate_capacity_mw(self, value):
        if value < 0: raise serializers.ValidationError("Capacity cannot be negative.")
        return value
    def validate_image(self, value):
        # Vercel's standard function request body limit is 4.5 MB. Leave room
        # for multipart boundaries and the other project fields in the request.
        if value and value.size > 4 * 1024 * 1024: raise serializers.ValidationError("Image must be 4 MB or smaller.")
        return value
class TeamRoleSerializer(serializers.ModelSerializer):
    class Meta: model = TeamRole; fields = ["role", "count", "order"]
class ToolSerializer(serializers.ModelSerializer):
    class Meta: model = Tool; fields = ["name", "quantity", "order"]
class EnquirySerializer(serializers.ModelSerializer):
    class Meta: model = Enquiry; fields = ["id", "name", "phone", "message", "status", "created_at"]
    read_only_fields = ["id", "created_at"]
