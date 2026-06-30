from django.contrib import admin
from .models import Project, Ticket

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    # What columns to display in the list view
    list_display = ('name', 'created_at')
    # Add a search bar for project names
    search_fields = ('name',)

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    # What columns to display
    list_display = ('title', 'project', 'status', 'priority', 'assigned_to', 'created_at')
    # Add filter options on the right-hand sidebar
    list_filter = ('status', 'priority', 'project')
    # Add a search bar for ticket titles and descriptions
    search_fields = ('title', 'description')