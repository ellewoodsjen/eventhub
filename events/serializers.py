from rest_framework import serializers
from .models import Event, Category


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug"]


class EventSerializer(serializers.ModelSerializer):
    category_detail = CategorySerializer(source="category", read_only=True)
    organizer_email = serializers.EmailField(source="organizer.email", read_only=True)
    attendee_count = serializers.IntegerField(source="attendees.count", read_only=True)

    class Meta:
        model = Event
        fields = [
            "id", "title", "description", "price", "max_capacity", "is_active",
            "date", "category", "category_detail", "organizer_email", "attendee_count",
        ]

    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError("Price cannot be negative.")
        return value