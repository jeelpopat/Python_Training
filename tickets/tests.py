from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Project, Ticket

class TicketAPITests(APITestCase):

    def setUp(self):
        """
        This runs BEFORE every single test method. 
        We use it to set up test seed data.
        """
        # Create a test user
        self.user = User.objects.create_user(username='testuser', password='securepassword123')
        
        # Create a test project
        self.project = Project.objects.create(
            name="Core Platform V1", 
            description="Testing enterprise architecture"
        )
        
        # Define our URL endpoints using reverse routing
        self.project_list_url = reverse('project-list')  # Generates: /api/projects/
        self.ticket_list_url = reverse('ticket-list')    # Generates: /api/tickets/

    def test_create_project_api(self):
        """Ensure we can successfully create a new project via POST request."""
        data = {
            "name": "New Web App",
            "description": "Building a modern UI"
        }
        
        # Act: Send a POST request to our API endpoint
        response = self.client.post(self.project_list_url, data, format='json')
        
        # Assert: Verify the response code is 201 Created
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        
        # Assert: Verify the data was actually written to our temporary SQLite database
        self.assertEqual(Project.objects.count(), 2) # 1 from setUp + 1 from this request
        self.assertEqual(Project.objects.latest('id').name, "New Web App")

    def test_create_ticket_api(self):
        """Ensure we can create a ticket and the fallback user logic functions correctly."""
        data = {
            "title": "Fix memory leak in background worker",
            "description": "The celery worker crashes every 4 hours.",
            "status": "TODO",
            "priority": "HIGH",
            "project": self.project.id
        }
        
        # Act: Send POST request without explicitly authenticating
        response = self.client.post(self.ticket_list_url, data, format='json')
        
        # Assert: Verify success status code
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        
        # Assert: Ensure our perform_create fallback logic assigned the creator automatically
        created_ticket = Ticket.objects.latest('id')
        self.assertEqual(created_ticket.created_by, self.user)