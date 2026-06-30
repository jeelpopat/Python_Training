from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Project, Ticket

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ['id', 'name', 'description', 'created_at']

class TicketSerializer(serializers.ModelSerializer):
    # Nesting the serializers so we get full details about the project and user
    project_detail = ProjectSerializer(source='project', read_only=True)
    assigned_to_detail = UserSerializer(source='assigned_to', read_only=True)
    created_by_detail = UserSerializer(source='created_by', read_only=True)

    class Meta:
        model = Ticket
        fields = [
            'id', 'title', 'description', 'status', 'priority', 
            'project', 'assigned_to', 'created_by',
            'project_detail', 'assigned_to_detail', 'created_by_detail',
            'created_at', 'updated_at'
        ]
        # Make these read-only so they are handled automatically behind the scenes
        read_only_fields = ['created_by', 'created_at', 'updated_at']