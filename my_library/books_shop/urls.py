from django.urls import path, include
from rest_framework import routers
from .views import (UserProfileViewSet, AuthorViewSet, GenreListAPIView, LimitationViewSet,
                    BookListAPIView, FavoriteBookViewSet, FavoriteItemViewSet)

router = routers.SimpleRouter()
router.register(r'user', UserProfileViewSet)
router.register(r'author', AuthorViewSet)
router.register(r'limitation', LimitationViewSet)
router.register(r'FavoriteBook', FavoriteBookViewSet)
router.register(r'favorite_item', FavoriteItemViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('genre/', GenreListAPIView.as_view(), name='genre_list'),
    path('book/', BookListAPIView.as_view(), name='book_list'),
]


