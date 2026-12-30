from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from unittest.mock import patch
from api_view_users.models import User
from .models import FavoriteArtist

class FavoriteArtistTests(APITestCase):

    def setUp(self):
        self.usuario = User.objects.create(nombre="Paula",apellidos="Rey", email="paula@gmail.com")
        self.artista = FavoriteArtist.objects.create(usuario=self.usuario, id_artista_spotify="4KWTAlx2RvbpseOGMEmROg")
        self.url_lista = reverse("favorite_artist_list", kwargs={"id_usuario": self.usuario.id})
        self.url_detalle = reverse("favorite_artist_detail",
            kwargs={
                "id_usuario": self.usuario.id,
                "id_artista_spotify": self.artista.id_artista_spotify
            }
        )

    @patch("api_view_favorite_artists.views.obtener_artista")
    def test_crear_artista_favorito(self, mock_obtener_artista):
        id_artista = self.artista.id_artista_spotify
        self.artista.delete()
        mock_obtener_artista.return_value = {
            "id": id_artista
        }
        datos = {
            "id_artista_spotify": id_artista
        }
        response = self.client.post(self.url_lista, datos, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(FavoriteArtist.objects.filter( usuario=self.usuario, id_artista_spotify=id_artista ).exists())
        mock_obtener_artista.assert_called_once_with(id_artista)

    def test_crear_artista_favorito_duplicado(self):
        datos = {
            "id_artista_spotify": self.artista.id_artista_spotify
        }
        response = self.client.post(self.url_lista, datos, format="json")
        self.assertEqual(response.status_code, status.HTTP_409_CONFLICT)
        self.assertEqual(FavoriteArtist.objects.count(), 1)

    def test_obtener_artistas_favoritos(self):
        response = self.client.get(self.url_lista)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["artistas favoritos"]), 1)
        self.assertEqual(response.data["artistas favoritos"][0]["id_artista_spotify"],self.artista.id_artista_spotify)

    def test_eliminar_artista_favorito(self):
        response = self.client.delete(self.url_detalle)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertFalse(FavoriteArtist.objects.filter(id=self.artista.id).exists())