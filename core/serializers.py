from rest_framework import serializers
from .models import Event, Alert

class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = ['id', 'source_name', 'event_type', 'severity', 'description', 'timestamp']
        read_only_fields = ['id', 'timestamp']

class AlertSerializer(serializers.ModelSerializer):
    # We nest the event data inside the alert so the frontend sees the full context
    event_details = EventSerializer(source='event', read_only=True)

    class Meta:
        model = Alert
        fields = ['id', 'event', 'event_details', 'status', 'created_at']
        read_only_fields = ['id', 'event', 'created_at'] # Users can ONLY update 'status'