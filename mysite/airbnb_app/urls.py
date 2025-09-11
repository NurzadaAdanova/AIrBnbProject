from .views import *
from rest_framework import routers
from django.urls import path, include


router = routers.SimpleRouter()

router.register(r'users', UserProfileViewSet, basename='users')
router.register(r'images', PropertyImageViewSet, basename='images')
router.register(r'bookings', BookingViewSet, basename='bookings')
router.register(r'reviews', ReviewViewSet, basename='reviews')
router.register(r'amenities', AmenityViewSet, basename='amenities')


urlpatterns = [
    path('', include(router.urls)),
    path('properties/', PropertyListAPIView.as_view(), name='property_list'),
    path('properties/<int:pk>/', PropertyDetailAPIView.as_view(), name='property_detail')
    ]