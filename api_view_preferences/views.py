from django.shortcuts import render
from django.http import Http404
from django.shortcuts import get_object_or_404
from django.db import DatabaseError, IntegrityError
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from requests.exceptions import HTTPError, RequestException
from api_view_users.models import User
from api_view_spotify.services import obtener_cancion
from .models import Preference
from .serializers import PreferenceSerializer, UpdatePreferenceSerializer

class PreferenceListAPIView(APIView):

    def get(self, request, id_usuario):
        try:
            preferencias = Preference.objects.filter(usuario_id=id_usuario)
            data = PreferenceSerializer(preferencias, many=True).data
            return Response({"preferencias": data}, status=status.HTTP_200_OK)

        except DatabaseError:
            return Response({"error": "Error al obtener las preferencias del usuario"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def post(self, request, id_usuario):
        try:
            serializer = PreferenceSerializer(data=request.data)

            if not serializer.is_valid():
                return Response({"error": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

            user = get_object_or_404(User, pk=id_usuario)
            id_cancion_spotify = serializer.validated_data["id_cancion_spotify"]

            if Preference.objects.filter(usuario=user, id_cancion_spotify=id_cancion_spotify).exists():
                return Response({"error": "la preferencia ya existe"}, status=status.HTTP_409_CONFLICT)

            obtener_cancion(id_cancion_spotify)

            preferencia = serializer.save(usuario=user)
            return Response({"mensaje": "preferencia registrada correctamente", "id_preferencia": preferencia.id}, status=status.HTTP_201_CREATED)
        
        except Http404:
            return Response({"error": "Usuario no encontrado"}, status=status.HTTP_404_NOT_FOUND)

        except HTTPError as error:
            if error.response.status_code == 404:
                return Response({"error": "La cancion no existe en Spotify"}, status=status.HTTP_404_NOT_FOUND)

            return Response({"error": "Error en la API de Spotify"}, status=status.HTTP_502_BAD_GATEWAY)

        except RequestException:
            return Response({"error": "Error de conexion con Spotify"}, status=status.HTTP_502_BAD_GATEWAY)

        except IntegrityError:
            return Response({"error": "La preferencia ya existe o el usuario no es valido"}, status=status.HTTP_409_CONFLICT)

        except DatabaseError:
            return Response({"error": "Error al registrar la preferencia del usuario"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        






class PreferenceDetailAPIView(APIView):
    def get_object(self, id_usuario, id_cancion_spotify):
        return get_object_or_404(Preference, usuario_id=id_usuario, id_cancion_spotify=id_cancion_spotify)

    def handle_exception(self, exc):
        if isinstance(exc, Http404):
            return Response({"error": "Preferencia no encontrada"}, status=status.HTTP_404_NOT_FOUND)
        return super().handle_exception(exc)


    def put(self, request, id_usuario, id_cancion_spotify):
        try:
            preferencia = self.get_object(id_usuario, id_cancion_spotify)
            serializer = UpdatePreferenceSerializer(preferencia,data=request.data)

            if not serializer.is_valid():
                return Response({"error": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
            
            serializer.save()
            return Response({"mensaje": "Preferencia actualizada correctamente"}, status=status.HTTP_200_OK)

        except DatabaseError:
            return Response({"error": "Error al actualizar la preferencia"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def delete(self, request, id_usuario, id_cancion_spotify):
        try:
            preferencia = self.get_object(id_usuario, id_cancion_spotify)

            preferencia.delete()

            return Response({"mensaje": "Preferencia eliminada correctamente"}, status=status.HTTP_200_OK)

        except DatabaseError:
            return Response({"error": "Error al eliminar la preferencia"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)