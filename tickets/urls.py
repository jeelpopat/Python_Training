from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProjectViewSet, TicketViewSet

router = DefaultRouter()
# The 'r' before the string means "raw string"
router.register(r'projects', ProjectViewSet)
router.register(r'tickets', TicketViewSet)

urlpatterns = [
    path('', include(router.urls)),
]