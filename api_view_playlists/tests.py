from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from unittest.mock import patch
from api_view_users.models import User
from .models import Playlist, PlaylistSong

class PlaylistTests(APITestCase):

    def setUp(self):
        self.usuario = User.objects.create(nombre="Paula", apellidos="Rey", email="paula@gmail.com")
        self.playlist = Playlist.objects.create(usuario=self.usuario, nombre="Mis canciones favoritas", descripcion="Coleccion de canciones favoritas")
        self.cancion = PlaylistSong.objects.create(playlist=self.playlist, id_cancion_spotify="7GF92haKwJg9WUdnkTxRtr")
        self.url_lista = reverse("playlist_list",kwargs={"id_usuario": self.usuario.id})
        self.url_detalle = reverse("playlist_detail",
            kwargs={
                "id_usuario": self.usuario.id,
                "id_playlist": self.playlist.id
            }
        )
        self.url_canciones = reverse("playlist_song_list",
            kwargs={
                "id_usuario": self.usuario.id,
                "id_playlist": self.playlist.id
            }
        )
        self.url_cancion_detalle = reverse("playlist_song_detail",
            kwargs={
                "id_usuario": self.usuario.id,
                "id_playlist": self.playlist.id,
                "id_cancion_spotify": self.cancion.id_cancion_spotify
            }
        )

    def test_crear_playlist(self):
        datos = {
            "nombre": "Musica para estudiar",
            "descripcion": "Canciones para estudiar"
        }
        response = self.client.post(self.url_lista, datos, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Playlist.objects.filter(usuario=self.usuario,nombre=datos["nombre"]).exists())

    def test_obtener_playlists(self):
        response = self.client.get(self.url_lista)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["playlists"]), 1)
        self.assertEqual(response.data["playlists"][0]["id"],self.playlist.id)

    def test_obtener_playlist(self):
        response = self.client.get(self.url_detalle)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["id"], self.playlist.id)
        self.assertEqual(response.data["nombre"], self.playlist.nombre)

    def test_modificar_playlist(self):
        datos = {
            "nombre": "Mis canciones actualizadas",
            "descripcion": "Nueva descripcion"
        }
        response = self.client.put(self.url_detalle, datos, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.playlist.refresh_from_db()
        self.assertEqual(self.playlist.nombre, datos["nombre"])
        self.assertEqual(self.playlist.descripcion, datos["descripcion"])        

    def test_eliminar_playlist(self):
        response = self.client.delete(self.url_detalle)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertFalse(Playlist.objects.filter(id=self.playlist.id).exists())
        self.assertFalse(PlaylistSong.objects.filter(id=self.cancion.id).exists())

    @patch("api_view_playlists.views.obtener_cancion")
    def test_agregar_cancion(self, mock_obtener_cancion):
        mock_obtener_cancion.return_value = {
            "id": "0F1svfSx95E3qDBySn719G",
            "name": "Cancion de prueba",
            "artists": [{"name": "Artista de prueba"}]
        }
        datos = {
            "id_cancion_spotify": "0F1svfSx95E3qDBySn719G"
        }
        response = self.client.post(self.url_canciones, datos, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(PlaylistSong.objects.filter(playlist=self.playlist, id_cancion_spotify=datos["id_cancion_spotify"]).exists())
        mock_obtener_cancion.assert_called_once_with(
            datos["id_cancion_spotify"]
        )

    def test_agregar_cancion_duplicada(self):
        datos = {
            "id_cancion_spotify": self.cancion.id_cancion_spotify
        }
        response = self.client.post(self.url_canciones, datos, format="json")
        self.assertEqual(response.status_code, status.HTTP_409_CONFLICT)
        self.assertEqual(PlaylistSong.objects.count(), 1)

    @patch("api_view_playlists.views.obtener_cancion")
    def test_obtener_canciones(self, mock_obtener_cancion):
        mock_obtener_cancion.return_value = {
            "id": self.cancion.id_cancion_spotify,
            "name": "Cancion de prueba",
            "artists": [
                {"name": "Artista de prueba"}
            ]
        }
        response = self.client.get(self.url_canciones)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["canciones"]), 1)
        self.assertEqual(response.data["canciones"][0]["id_cancion_spotify"],self.cancion.id_cancion_spotify)
        self.assertEqual(response.data["canciones"][0]["nombre_cancion"], "Cancion de prueba")
        self.assertEqual(response.data["canciones"][0]["artistas"], ["Artista de prueba"]
        )
        mock_obtener_cancion.assert_called_once_with(
            self.cancion.id_cancion_spotify
        )

    def test_eliminar_cancion(self):
        response = self.client.delete(self.url_cancion_detalle)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertFalse(PlaylistSong.objects.filter(id=self.cancion.id).exists())