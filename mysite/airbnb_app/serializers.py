from rest_framework import serializers
from .models import *
import joblib
from django.conf import settings
import os

model_path = os.path.join(settings.BASE_DIR, 'model.pkl')
model = joblib.load(model_path)

vec_path = os.path.join(settings.BASE_DIR, 'vec.pkl')
vec = joblib.load(vec_path)



class   UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class AmenitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Amenity
        fields = '__all__'


class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = '__all__'


class PropertyListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Property
        fields = ['id', 'property_name', 'title', 'price_per_night', 'city']


class PropertyDetailSerializer(serializers.ModelSerializer):
    owner = UserProfileSerializer(read_only=True)
    images = PropertyImageSerializer(many=True, read_only=True)
    amenities = AmenitySerializer(many=True, read_only=True)

    class Meta:
        model = Property
        fields = '__all__'



class BookingSerializer(serializers.ModelSerializer):
    guest = UserProfileSerializer(read_only=True)

    class Meta:
        model = Booking
        fields = '__all__'


class ReviewSerializer(serializers.ModelSerializer):
    guest = UserProfileSerializer(read_only=True)
    check_comment = serializers.SerializerMethodField()

    class Meta:
        model = Review
        fields = '__all__'

    def get_check_comment(self, obj):
        prediction = model.predict(vec.transform([obj.comment]))
        return prediction[0]
