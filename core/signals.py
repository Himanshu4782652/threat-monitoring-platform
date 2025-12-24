from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Event, Alert

@receiver(post_save, sender=Event)
def create_alert_on_high_severity(sender, instance, created, **kwargs):
    """
    Triggered automatically after an Event is saved.
    Checks if the severity is HIGH or CRITICAL.
    If so, creates a corresponding Alert.
    """
    if created:
        # Check if severity is High or Critical
        if instance.severity in [Event.Severity.HIGH, Event.Severity.CRITICAL]:
            # Use get_or_create to prevent duplicate alerts for the same event
            Alert.objects.get_or_create(event=instance)