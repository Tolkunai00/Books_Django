from django.contrib import admin
from .models import (UserProFile, Author,Book, Genre, Limitation, FavoriteBook, FavoriteItem)
from modeltranslation.admin import TranslationAdmin

@admin.register(UserProFile, Author, Book, Genre)
class ProductAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

admin.site.register(Limitation)
admin.site.register(FavoriteBook)
admin.site.register(FavoriteItem)

