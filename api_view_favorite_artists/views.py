from django.shortcuts import render
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from django.db import DatabaseError, IntegrityError
from rest_framework.response import Response
from django.http import Http404
from rest_framework import status
from requests.exceptions import HTTPError, RequestException
from api_view_users.models import User
from api_view_spotify.services import obtener_artista
from .models import FavoriteArtist
from .serializers import FavoriteArtistSerializer

class FavoriteArtistListAPIView(APIView):
    def get(self, request, id_usuario):
        try:
            artistas = FavoriteArtist.objects.filter(usuario_id=id_usuario)
            data = FavoriteArtistSerializer(artistas, many=True).data
            return Response({"artistas favoritos": data}, status=status.HTTP_200_OK)

        except DatabaseError:
            return Response({"error": "Error al obtener los artistas favoritos del usuario"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def post(self, request, id_usuario):
        try:
            serializer = FavoriteArtistSerializer(data=request.data)

            if not serializer.is_valid():   
                return Response({"error": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

            user = get_object_or_404(User, pk=id_usuario)
            id_artista_spotify = serializer.validated_data["id_artista_spotify"]

            if FavoriteArtist.objects.filter(usuario = user, id_artista_spotify=id_artista_spotify).exists():
                return Response({"error": "El artista ya esta registrado como favorito"}, status=status.HTTP_409_CONFLICT)

            obtener_artista(id_artista_spotify)
            favorito = serializer.save(usuario=user)

            return Response({"mensaje": "Artista registrado como favorito correctamente", "id_favorito": favorito.id}, status=status.HTTP_201_CREATED)

        except Http404:
            return Response({"error": "El usuario no existe"}, status=status.HTTP_404_NOT_FOUND)
        except HTTPError as error:
            if error.response.status_code == 404:
                return Response({"error": "El artista no existe en spotify"}, status=status.HTTP_404_NOT_FOUND)
            return Response({"error": "Error al consultar la API de spotify"}, status=status.HTTP_502_BAD_GATEWAY)

        except RequestException:
            return Response({"error": "Error de conexion con spotify"}, status=status.HTTP_502_BAD_GATEWAY)
        except IntegrityError:
            return Response({"error": "Conflicto al registrar el artista favorito"}, status=status.HTTP_409_CONFLICT)
        except DatabaseError:
            return Response({"error": "Error al registrar el artista favorito"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)        
        
class FavoriteArtistDetailAPIView(APIView):

    def get_object(self, id_usuario, id_artista_spotify):
        return get_object_or_404(FavoriteArtist, usuario_id=id_usuario, id_artista_spotify=id_artista_spotify)

    def handle_exception(self, exc):
        if isinstance(exc, Http404):
            return Response({"error": "Artista favorito no encontrado"}, status=status.HTTP_404_NOT_FOUND)
        return super().handle_exception(exc)

    def delete(self, request, id_usuario, id_artista_spotify):
        try:
            favorito = self.get_object(id_usuario, id_artista_spotify)
            favorito.delete()
            return Response({"mensaje": "Artista favorito eliminado correctamente"}, status=status.HTTP_200_OK)

        except DatabaseError:
            return Response({"error": "Error al eliminar el artista favorito"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)