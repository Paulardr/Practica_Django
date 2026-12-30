from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from .models import User

class UserTests(APITestCase):

    def setUp(self):
        self.usuario = User.objects.create(nombre="Paula", apellidos="Rey", email="paula@gmail.com")
        self.url_lista = reverse("user_list")
        self.url_detalle = reverse("user_detail", kwargs={"id_usuario": self.usuario.id})

    def test_crear_usuario(self):
        datos = {
            "nombre": "Beatriz",
            "apellidos": "Garcia",
            "email": "beatriz@gmail.com"
        }
        response = self.client.post( self.url_lista, datos, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(email="beatriz@gmail.com").exists())

    def test_crear_usuario_email_duplicado(self):
        datos = {
            "nombre": "Beatriz",
            "apellidos": "Garcia",
            "email": "paula@gmail.com"
        }
        response = self.client.post(self.url_lista, datos, format="json")
        self.assertEqual(response.status_code, status.HTTP_409_CONFLICT)
        self.assertEqual(User.objects.count(), 1)

    def test_obtener_usuarios(self):
        response = self.client.get(self.url_lista)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["Lista de usuarios"]), 1)

    def test_obtener_usuario(self):
        response = self.client.get(self.url_detalle)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["usuario"]["id"], self.usuario.id)
        self.assertEqual(response.data["usuario"]["email"], self.usuario.email)

    def test_obtener_usuario_no_existente(self):
        url = reverse("user_detail", kwargs={"id_usuario": 9999})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_modificar_usuario(self):
        datos = {
            "nombre": "Paula",
            "apellidos": "Rey del Rio",
            "email": "paula.actualizado@gmail.com"
        }
        response = self.client.put(self.url_detalle, datos, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.usuario.refresh_from_db()
        self.assertEqual(self.usuario.apellidos, "Rey del Rio")
        self.assertEqual(self.usuario.email, "paula.actualizado@gmail.com")

    def test_eliminar_usuario(self):
        response = self.client.delete(self.url_detalle)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertFalse(User.objects.filter(id=self.usuario.id).exists())