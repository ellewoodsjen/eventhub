from django.db.models import Q, F, Count
from .models import Event


def optimized_active_events():
    return Event.objects.active_with_details()


def cheap_or_webdev_events():
    return Event.objects.filter(Q(price__lt=50.00) | Q(category__slug="webdev"))


def overbooked_events():
    return (
        Event.objects
        .annotate(attendee_count=Count("attendees"))
        .filter(attendee_count__gt=F("max_capacity"))
    )