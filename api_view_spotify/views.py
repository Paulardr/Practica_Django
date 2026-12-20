from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from requests.exceptions import HTTPError, RequestException
from .services import obtener_artista, obtener_cancion

class SongAPIView(APIView):
    def get(self, request, id_cancion):
        try:
            cancion = obtener_cancion(id_cancion)
            return Response({"cancion": cancion}, status=status.HTTP_200_OK)

        except HTTPError as error:
            if error.response.status_code == 404:
                return Response({"error": "Cancion no encontrada"}, status=status.HTTP_404_NOT_FOUND)
            return Response({"error": "Error en la API de spotify"}, status=status.HTTP_502_BAD_GATEWAY)
        except RequestException:
            return Response({"error": "Error de conexion con spotify"}, status=status.HTTP_502_BAD_GATEWAY)

class ArtistAPIView(APIView):
    def get(self, request, id_artista):
        try:
            artista = obtener_artista(id_artista)
            return Response({"artista": artista}, status=status.HTTP_200_OK)

        except HTTPError as error:
            if error.response.status_code == 404:
                return Response({"error": "artista no encontrado"}, status=status.HTTP_404_NOT_FOUND)
            return Response({"error": "Error en la API de spotify"}, status=status.HTTP_502_BAD_GATEWAY)
        except RequestException:
            return Response({"error": "Error de conexion con spotify"}, status=status.HTTP_502_BAD_GATEWAY)



