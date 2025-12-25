from django_filters import FilterSet
from .models import Hotel, Room

class HotelListFilter(FilterSet):
    class Meta:
        model = Hotel
        fields = {
            'country': ['exact'],
            'city': ['exact'],
            'hotel_stars': ['exact'],
            'service': ['exact'],
        }


class RoomListFilter(FilterSet):
    class Meta:
        model = Room
        fields = {
            'room_type': ['exact'],
            'room_status': ['exact'],
            'price': [ 'gte', 'lte'],
        }
