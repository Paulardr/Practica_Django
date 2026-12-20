from django.urls import path
from .views import SongAPIView, ArtistAPIView

urlpatterns = [
    path("canciones/<str:id_cancion>", SongAPIView.as_view(), name="song_detail"),
    path("artistas/<str:id_artista>", ArtistAPIView.as_view(), name="artist_detail"),
]