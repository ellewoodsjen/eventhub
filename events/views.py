from rest_framework import viewsets, permissions
from .models import Event
from .serializers import EventSerializer


class EventViewSet(viewsets.ModelViewSet):
    serializer_class = EventSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        qs = Event.objects.active_with_details()
        category = self.request.query_params.get("category")
        max_price = self.request.query_params.get("max_price")
        if category:
            qs = qs.filter(category__slug=category)
        if max_price:
            qs = qs.filter(price__lte=max_price)
        return qs

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)