from django.urls import path, include
from rest_framework import routers
from .views import (
    UserProfileListAPIView,
    UserProfileDetailAPIView,RegisterView,LoginView,LogoutView,
    CityListAPIView,CityDetailAPIView,
    HotelListAPIView,HotelDetailAPIView,
    RoomViewSet,
    BookingViewSet,
    ReviewViewSet
)

# создаём роутер
router = routers.SimpleRouter()
router.register(r'rooms', RoomViewSet)
router.register(r'bookings', BookingViewSet)
router.register(r'reviews', ReviewViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('user/', UserProfileListAPIView.as_view(), name='user_list'),
    path('user/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user_detail'),
    path('city/', CityListAPIView.as_view(), name='city_list'),
    path('city/<int:pk>/', CityDetailAPIView.as_view(), name='city_detail'),
    path('hotel/', HotelListAPIView.as_view(), name='hotel_list'),
    path('hotel/<int:pk>/', HotelDetailAPIView.as_view(), name='hotel_detail'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='register'),
    path('logout/', LogoutView.as_view(), name='logout'),
]