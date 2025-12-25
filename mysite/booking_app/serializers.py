from phonenumbers.geocoder import description_for_number
from rest_framework import serializers
from .models import *
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('first_name', 'username','age',  'password',  'phone_number')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }



class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_image']


class CountryNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']


class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id','photo','first_name', 'last_name', 'user_role']

class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'user_role']




class CityListSerializer(serializers.ModelSerializer):
    country = CountrySerializer()

    class Meta:
        model = City
        fields = ['id', 'city_name', 'city_image', 'country']






class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['service_name', 'service_image']





# HotelImage
class HotelImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelImage
        fields = ['image']


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name',]

class HotelListSerializer(serializers.ModelSerializer):
    city = CitySerializer()
    hotel_img = HotelImageSerializer(many=True, read_only=True)
    avg_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()


    class Meta:
        model = Hotel
        fields = ['id', 'hotel_name','hotel_img',
                  'hotel_stars','city',
                  'description','avg_rating','count_people']

    def get_avg_rating(self, obj):  # ✔️ метод на уровне сериализатора
        return obj.get_avg_rating()

    def get_count_people(self, obj):
        return obj.get_count_people()



class CityDetailSerializer(serializers.ModelSerializer):
    hotels = HotelListSerializer(many=True, read_only=True)


    class Meta:
        model = City
        fields = ['city_name', 'hotels']

# RoomImage
class RoomImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomImage
        fields = ['image']

class RoomSerializer(serializers.ModelSerializer):
    room_img = RoomImageSerializer(many=True, read_only=True)

    class Meta:
        model = Room
        fields = ['room_number','room_img','room_type', 'room_status', 'price', 'description' ]


# Booking
class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'


# Review
class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'



class HotelDetailSerializer(serializers.ModelSerializer):
    hotel_img = HotelImageSerializer(many=True, read_only=True)
    city = CitySerializer()
    country = CountryNameSerializer()
    service = ServiceSerializer(many=True)
    owner = UserProfileSerializer()
    avg_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()
    room_list = RoomSerializer(many=True, read_only=True, source='room_set')
    review = ReviewSerializer(many=True, read_only=True, source='review_set')


    class Meta:
        model = Hotel
        fields = [
                'hotel_name', 'street', 'postal_code', 'hotel_img','room_list','review',
                'hotel_stars', 'city', 'country',
                'description', 'hotel_video', 'service', 'owner', 'avg_rating', 'count_people'
        ]

    def get_avg_rating(self, obj):  # ✔️ метод на уровне сериализатора
        return obj.get_avg_rating()

    def get_count_people(self, obj):
        return obj.get_count_people()
