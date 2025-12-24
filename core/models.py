from django.db import models

class Event(models.Model):
    """
    Represents a raw security event ingested from an external source.
    """
    class Severity(models.TextChoices):
        LOW = 'LOW', 'Low'
        MEDIUM = 'MEDIUM', 'Medium'
        HIGH = 'HIGH', 'High'
        CRITICAL = 'CRITICAL', 'Critical'

    source_name = models.CharField(max_length=100, help_text="Origin of the event (e.g., Firewall, IDPS)")
    event_type = models.CharField(max_length=100, help_text="Type of attack/event (e.g., SQL Injection)")
    severity = models.CharField(
        max_length=20, 
        choices=Severity.choices, 
        db_index=True  # Index added for faster filtering
    )
    description = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True, db_index=True) # Index for sorting/filtering by time

    class Meta:
        ordering = ['-timestamp'] # Default to newest events first

    def __str__(self):
        return f"{self.source_name} - {self.event_type} ({self.severity})"


class Alert(models.Model):
    """
    Represents an actionable alert generated from a high-severity event.
    """
    class Status(models.TextChoices):
        OPEN = 'OPEN', 'Open'
        ACKNOWLEDGED = 'ACKNOWLEDGED', 'Acknowledged'
        RESOLVED = 'RESOLVED', 'Resolved'

    # OneToOne ensures an event creates only ONE unique alert
    event = models.OneToOneField(
        Event, 
        on_delete=models.CASCADE, 
        related_name='alert'
    )
    status = models.CharField(
        max_length=20, 
        choices=Status.choices, 
        default=Status.OPEN,
        db_index=True # Index for filtering alerts by status
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Alert: {self.event.id} - {self.status}"