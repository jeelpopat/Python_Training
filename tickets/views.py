from rest_framework import viewsets, permissions
from .models import Project, Ticket
from .serializers import ProjectSerializer, TicketSerializer

class ProjectViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows projects to be viewed or edited.
    """
    queryset = Project.objects.all().order_by('-created_at')
    serializer_class = ProjectSerializer
    # Allow any client to access for now during testing
    permission_classes = [permissions.AllowAny]

class TicketViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows tickets to be viewed or edited.
    """
    queryset = Ticket.objects.all().order_by('-priority')
    serializer_class = TicketSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        # Automatically assign the logged-in user as the creator of the ticket
        # If no user is logged in, fallback to the first user or superuser for testing
        if self.request.user.is_authenticated:
            serializer.save(created_by=self.request.user)
        else:
            from django.contrib.auth.models import User
            fallback_user = User.objects.first()
            serializer.save(created_by=fallback_user)