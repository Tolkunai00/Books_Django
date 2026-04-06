from modeltranslation.translator import TranslationOptions,register
from .models import UserProFile, Author, Genre, Book

@register(UserProFile)
class UserProFileTranslationOptions(TranslationOptions):
    fields = ('first_name', 'last_name')

@register(Author)
class AuthorTranslationOptions(TranslationOptions):
    fields = ('author_name',)

@register(Genre)
class GenreTranslationOptions(TranslationOptions):
    fields = ('genre_name',)

@register(Book)
class BookTranslationOptions(TranslationOptions):
    fields = ('book_name','descriptions')