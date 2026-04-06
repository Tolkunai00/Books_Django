from django_filters.rest_framework import FilterSet
from .models import Book

class BookFilter(FilterSet):
    class Meta:
        model = Book
        fields = {
            'book_name': ['exact'],
            'author': ['exact'],
            'year_public': ['gt', 'lt'],
            'genre': ['exact'],
            'date': ['gt', 'lt'],
        }