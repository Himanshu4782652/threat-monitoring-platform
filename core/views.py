from rest_framework import generics, viewsets, permissions
from django_filters.rest_framework import DjangoFilterBackend
from .models import Event, Alert
from .serializers import EventSerializer, AlertSerializer
from .permissions import IsAdminOrReadOnly

# 1. Event Ingestion API (POST only)
class EventCreateView(generics.CreateAPIView):
    """
    API endpoint to ingest security events.
    Anyone with a valid token can post events (or restricted to specific agents).
    """
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [permissions.IsAuthenticated] 

# 2. Alert Management API (List, Filter, Update)
class AlertViewSet(viewsets.ModelViewSet):
    """
    API endpoint to view and manage alerts.
    - GET: Admins & Analysts
    - PATCH/PUT: Admins Only (to update status)
    """
    queryset = Alert.objects.all()
    serializer_class = AlertSerializer
    permission_classes = [IsAdminOrReadOnly]
    
    # Enable Filtering
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['status', 'event__severity'] # Filter by status or original event severity
    
    # Restrict HTTP methods (No creating/deleting alerts manually via API, only updating)
    http_method_names = ['get', 'patch', 'head', 'options']