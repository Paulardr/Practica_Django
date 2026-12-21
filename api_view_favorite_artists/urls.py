from django.urls import path
from .views import FavoriteArtistListAPIView, FavoriteArtistDetailAPIView

urlpatterns = [
    path("usuarios/<int:id_usuario>/artistas-favoritos", FavoriteArtistListAPIView.as_view(), name="favorite_artist_list"),
    path("usuarios/<int:id_usuario>/artistas-favoritos/<str:id_artista_spotify>", FavoriteArtistDetailAPIView.as_view(), name="favorite_artist_detail"),
]