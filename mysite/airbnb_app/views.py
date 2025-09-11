from rest_framework import viewsets, generics
from .models import *
from .serializers import *
from .filters import *
from .permissions import *
from rest_framework import viewsets, generics, permissions
from .pagination import PropertyPagination, BookingPagination, ReviewPagination
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer


class PropertyListAPIView(generics.ListAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = PropertyFilter
    search_fields = ['max_guests']
    ordering_fields = ['price_per_night']
    pagination_class = PropertyPagination
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class PropertyDetailAPIView(generics.ListAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyDetailSerializer


class PropertyImageViewSet(viewsets.ModelViewSet):
    queryset = PropertyImage.objects.all()
    serializer_class = PropertyImageSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = PropertyFilter
    search_fields = ['created_at']
    ordering_fields = ['check_in', 'check_out']
    pagination_class = BookingPagination
    permission_classes = [permissions.IsAuthenticated, IsBookingOwnerOrHost]



class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_class = ReviewFilter
    search_fields = ['created_at']
    pagination_class = ReviewPagination
    # permission_classes = [permissions.IsAuthenticated, IsReviewOwner]



class AmenityViewSet(viewsets.ModelViewSet):
    queryset = Amenity.objects.all()
    serializer_class = AmenitySerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = AmenityFilter
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
