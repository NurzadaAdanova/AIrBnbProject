from modeltranslation.translator import register, TranslationOptions
from .models import *


@register(Property)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('property_name', 'title', 'description')


@register(Booking)
class BookingTranslationOptions(TranslationOptions):
    fields = ('booking_name',)


@register(Amenity)
class AmenityTranslationOptions(TranslationOptions):
    fields = ('name',)


@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('review_name', 'comment',)
