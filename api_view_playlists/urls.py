from django.urls import path

from .views import PlaylistListAPIView, PlaylistDetailAPIView, PlaylistSongListAPIView, PlaylistSongDetailAPIView

urlpatterns = [
    path("usuarios/<int:id_usuario>/playlists", PlaylistListAPIView.as_view(), name="playlist_list"),
    path("usuarios/<int:id_usuario>/playlists/<int:id_playlist>", PlaylistDetailAPIView.as_view(), name="playlist_detail"),
    path("usuarios/<int:id_usuario>/playlists/<int:id_playlist>/canciones", PlaylistSongListAPIView.as_view(), name="playlist_song_list"),
    path("usuarios/<int:id_usuario>/playlists/<int:id_playlist>/canciones/<str:id_cancion_spotify>", PlaylistSongDetailAPIView.as_view(), name="playlist_song_detail"),
]