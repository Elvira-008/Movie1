from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (ProfileViewSet, CountryViewSet, DirectorViewSet,
                     ActorViewSet, GenreViewSet, MovieViewSet, MovieLanguagesViewSet,
                     MomentsViewSet, RatingViewSet, FavoriteViewSet, FavoriteMovieViewSet, HistoryViewSet,
                    RegisterView, CustomLoginView, LogoutView)


router = DefaultRouter()
router.register('profile',  ProfileViewSet, basename='profile')
router.register('country', CountryViewSet, basename='country')
router.register('director', DirectorViewSet, basename='director')
router.register('actor', ActorViewSet, basename='actor')
router.register('genre', GenreViewSet, basename='genre')
router.register('movie', MovieViewSet, basename='movie')
router.register('movieLanguages', MovieLanguagesViewSet, basename='movie-languages')
router.register('moments', MomentsViewSet, basename='moments')
router.register('rating', RatingViewSet, basename='rating')
router.register('favorite', FavoriteViewSet, basename='favorite')
router.register('favoriteMovie', FavoriteMovieViewSet, basename='favorite-movie')
router.register('history', HistoryViewSet, basename='history')

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logaut')
]


