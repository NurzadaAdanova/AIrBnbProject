from django_filters import FilterSet
from .models import *


class AmenityFilter(FilterSet):
    class Meta:
        model = Amenity
        fields = {
            'name': ['exact'],
        }

class ReviewFilter(FilterSet):
    class Meta:
        model = Review
        fields = {
            'review_name': ['exact'],
            'rating': ['gt', 'lt']

        }

class BookingFilter(FilterSet):
    class Meta:
        model = Booking
        fields = {
            'booking_name': ['exact'],
        }


class PropertyFilter(FilterSet):
    class Meta:
        model = Property
        fields = {
            'property_name': ['exact'],
            'city': ['gt', 'lt']

        }