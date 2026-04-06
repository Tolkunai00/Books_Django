from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField

class UserProFile(AbstractUser):
    age = models.PositiveIntegerField(validators=[MinValueValidator(6), MaxValueValidator(100)], null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'

class Author(models.Model):
    author_name = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.author_name}'

class Genre(models.Model):
    genre_name = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.genre_name}'

class Limitation(models.Model):
    limitations_age = models.PositiveSmallIntegerField(validators=[MinValueValidator(6), MaxValueValidator(100)])

    def __str__(self):
        return f'{self.limitations_age}'

class Book(models.Model):
    book_name = models.CharField(max_length=100)
    author = models.ManyToManyField(Author)
    year_public = models.PositiveIntegerField()
    genre = models.ManyToManyField(Genre)
    limitations = models.ForeignKey(Limitation, on_delete=models.CASCADE)
    descriptions = models.TextField()
    created_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.book_name}, {self.author}'

class FavoriteBook(models.Model):
    favorite = models.ForeignKey(UserProFile, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.favorite}'

class FavoriteItem(models.Model):
    favorite_item = models.ForeignKey(FavoriteBook, on_delete=models.CASCADE)
    books = models.ForeignKey(Book, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.favorite_item}'





