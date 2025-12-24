from django.contrib import admin
from .models import Event, Alert

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('source_name', 'severity', 'timestamp')
    list_filter = ('severity', 'timestamp')

@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ('event', 'status', 'created_at')
    list_filter = ('status',)