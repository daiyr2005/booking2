from rest_framework.pagination import PageNumberPagination

class HotelListPagination(PageNumberPagination):
    page_size = 3


class RoomListPagination(PageNumberPagination):
    page_size = 8