from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from unittest.mock import patch
from api_view_users.models import User
from .models import Preference

class PreferenceTests(APITestCase):

    def setUp(self):
        self.usuario = User.objects.create(nombre="Paula", apellidos="Rey", email="paula@gmail.com")
        self.preferencia = Preference.objects.create(usuario=self.usuario, id_cancion_spotify="7GF92haKwJg9WUdnkTxRtr", tipo_preferencia="like")
        self.url_lista = reverse("preference_list",kwargs={"id_usuario": self.usuario.id})
        self.url_detalle = reverse("preference_detail",
            kwargs={
                "id_usuario": self.usuario.id,
                "id_cancion_spotify": self.preferencia.id_cancion_spotify
            }
        )

    @patch("api_view_preferences.views.obtener_cancion")
    def test_crear_preferencia(self, mock_obtener_cancion):
        mock_obtener_cancion.return_value = {
            "id": "0F1svfSx95E3qDBySn719G"
        }
        datos = {
            "id_cancion_spotify": "0F1svfSx95E3qDBySn719G",
            "tipo_preferencia": "dislike"
        }
        response = self.client.post(self.url_lista, datos, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Preference.objects.filter(usuario=self.usuario,id_cancion_spotify=datos["id_cancion_spotify"],tipo_preferencia="dislike").exists())
        mock_obtener_cancion.assert_called_once_with(datos["id_cancion_spotify"])

    def test_crear_preferencia_duplicada(self):
        datos = {
            "id_cancion_spotify": self.preferencia.id_cancion_spotify,
            "tipo_preferencia": "like"
        }
        response = self.client.post(self.url_lista, datos, format="json")
        self.assertEqual(response.status_code, status.HTTP_409_CONFLICT)
        self.assertEqual(Preference.objects.count(), 1)

    def test_crear_preferencia_tipo_invalido(self):
        datos = {
            "id_cancion_spotify": "0F1svfSx95E3qDBySn719G",
            "tipo_preferencia": "favorito"
        }
        response = self.client.post(self.url_lista, datos, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Preference.objects.count(), 1)

    def test_obtener_preferencias(self):
        response = self.client.get(self.url_lista)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["preferencias"]), 1)
        self.assertEqual(response.data["preferencias"][0]["id_cancion_spotify"], self.preferencia.id_cancion_spotify)

    def test_modificar_preferencia(self):
        datos = {
            "tipo_preferencia": "dislike"
        }
        response = self.client.put(self.url_detalle, datos, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.preferencia.refresh_from_db()
        self.assertEqual(self.preferencia.tipo_preferencia, "dislike")

    def test_eliminar_preferencia(self):
        response = self.client.delete(self.url_detalle)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertFalse(Preference.objects.filter(id=self.preferencia.id).exists())