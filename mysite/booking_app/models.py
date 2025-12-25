
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db.models import CharField
from phonenumber_field.modelfields import PhoneNumberField


class Country(models.Model):
    country_image = models.ImageField(upload_to='country_image/', null=True, blank=True)
    country_name = models.CharField(max_length=30, unique=True)


class UserProfile(AbstractUser):
    photo = models.ImageField(upload_to='user_image/', null=True, blank=True)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, null=True, blank=True)
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(15),
                                                       MaxValueValidator(60)],
                                           null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    ROLE_CHOICES = (
        ('client', 'client'),
        ('owner', 'owner'),
    )
    user_role = models.CharField(max_length=16, choices=ROLE_CHOICES, default='client')
    date_registered = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'


class City(models.Model):
    city_image = models.ImageField(upload_to='city_image/')
    city_name = models.CharField(max_length=30)
    country = models.ForeignKey(Country, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.country}, {self.city_name}'


class Service(models.Model):
    service_image = models.ImageField(upload_to='service_images')
    service_name = CharField(unique=True, max_length=50)

    def __str__(self):
        return self.service_name


class Hotel(models.Model):
    hotel_name = models.CharField(max_length=100)
    street = models.CharField(max_length=100)
    postal_code = models.PositiveIntegerField(unique=True, verbose_name='Почта')
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='hotels')
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    hotel_stars = models.PositiveSmallIntegerField(validators=[MinValueValidator(1),
                                                               MaxValueValidator(5)],
                                                   null=True, blank=True)
    hotel_video = models.FileField(upload_to='hotel_video', null=True, blank=True)
    description = models.TextField()
    service = models.ManyToManyField(Service)
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return self.hotel_name

    def get_avg_rating(self):
        ratings = self.reviews.all()
        if ratings.exists():
            return round(sum([i.stars for i in ratings ]) / ratings.count(), 1)
        return 0

    def get_count_people(self):
        return self.reviews.count()


class HotelImage(models.Model):
    image = models.ImageField(upload_to='hotel_images/')
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='hotel_img')

    def __str__(self):
        return f'{self.hotel}, {self.image}'


class Room(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    room_number = models.PositiveIntegerField()
    ROOM_TYPE_CHOICES = (
    ('стандарт', "стандарт"),
    ("семейный", "семейный"),
    ("одноместный", "одноместный"),
    ("люкс", "люкс"))
    room_type = models.CharField(max_length=20, choices=ROOM_TYPE_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    STATUS_CHOICES = (
    ("Свободно", "Свободно"),
    ("Занято", "Занято"),
    ("На обслуживании", "На обслуживании"))
    room_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Свободно")


class RoomImage(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='room_img')
    image = models.ImageField(upload_to='room_image')


    def __str__(self):
        return f'{self.room}, {self.image}'



class Booking(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField(null=True, blank=True)
    create_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user}, {self.hotel}'


class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name="reviews")
    stars = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    text = models.TextField()
    created_date = models.DateField()

    def __str__(self):
        return f'{self.user}, {self.hotel}'

# Create your models here.
