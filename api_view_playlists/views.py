from django.shortcuts import render
from rest_framework.views import APIView
from .serializers import PlaylistSerializer, PlaylistSongSerializer
from .models import PlaylistSong, Playlist
from rest_framework.response import Response
from rest_framework import status
from django.db import IntegrityError, DatabaseError
from django.shortcuts import get_object_or_404
from django.http import Http404
from api_view_users.models import User
from api_view_spotify.services import obtener_cancion
from requests.exceptions import HTTPError, RequestException

class PlaylistListAPIView(APIView):
    def get(self, request, id_usuario):
        try:
            playlists = Playlist.objects.filter(usuario_id=id_usuario)
            data = PlaylistSerializer(playlists, many=True).data
            return Response({"playlists": data}, status=status.HTTP_200_OK)

        except DatabaseError:
            return Response({"error": "Error al obtener las playlists"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def post(self, request, id_usuario):
        try:
            serializer = PlaylistSerializer(data=request.data)
            if not serializer.is_valid():
                return Response({"error": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

            user = get_object_or_404(User, pk=id_usuario)
            playlist = serializer.save(usuario=user)
            return Response({"mensaje": "playlist creada correctamente", "id_playlist": playlist.id},status=status.HTTP_201_CREATED)

        except Http404:
            return Response({"error": "el usuario no existe"}, status=status.HTTP_404_NOT_FOUND)
        except IntegrityError:
            return Response({"error": "error de integridad en la base de datos"}, status=status.HTTP_400_BAD_REQUEST)
        except DatabaseError:
            return Response({"error": "Error al crear la playlist"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class PlaylistDetailAPIView(APIView):
    def get_object(self, id_usuario, id_playlist):
        return get_object_or_404(Playlist, usuario_id=id_usuario, id=id_playlist)

    def handle_exception(self, exc):
        if isinstance(exc, Http404):
            return Response({"error": "playlist no encontrada"}, status=status.HTTP_404_NOT_FOUND)
        return super().handle_exception(exc)

    def get(self, request, id_usuario, id_playlist):
        try:
            playlist = self.get_object(id_usuario,id_playlist)
            data = PlaylistSerializer(playlist).data
            return Response(data, status=status.HTTP_200_OK)

        except DatabaseError:
            return Response({"error": "Error al obtener la playlist"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def put(self, request, id_usuario, id_playlist):
        try:
            playlist = self.get_object(id_usuario, id_playlist)
            serializer = PlaylistSerializer(playlist, data=request.data)

            if not serializer.is_valid():
                return Response({"error": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

            serializer.save()
            return Response({"mensaje": "playlist actualizada correctamente"}, status=status.HTTP_200_OK)

        except DatabaseError:
            return Response({"error": "Error al actualizar la playlist"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def delete(self, request, id_usuario, id_playlist):
        try:
            playlist = self.get_object(id_usuario, id_playlist)
            playlist.delete()
            return Response({"mensaje": "playlist eliminada correctamente"}, status=status.HTTP_200_OK)                

        except DatabaseError:
            return Response({"error": "Error al eliminar la playlist"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



class PlaylistSongListAPIView(APIView):
    def get_object(self, id_usuario, id_playlist):
        return get_object_or_404(Playlist, usuario_id=id_usuario, id=id_playlist)

    def handle_exception(self, exc):
        if isinstance(exc, Http404):
            return Response({"error": "playlist no encontrada"}, status=status.HTTP_404_NOT_FOUND)
        return super().handle_exception(exc)

    def get(self, request, id_usuario, id_playlist):
        try:
            playlist = self.get_object(id_usuario, id_playlist)
            canciones = PlaylistSong.objects.filter(playlist=playlist)
            data = PlaylistSongSerializer(canciones, many=True).data

            for cancion in data:
                informacion = obtener_cancion(cancion["id_cancion_spotify"])
                cancion["nombre_cancion"] = informacion["name"]

                artistas = []

                for artista in informacion["artists"]:
                    artistas.append(artista["name"])

                cancion["artistas"] = artistas

            return Response({"id_playlist": id_playlist, "canciones": data}, status=status.HTTP_200_OK)

        except HTTPError:
            return Response({"error": "Error al obtener informacion de las canciones desde Spotify"},status=status.HTTP_502_BAD_GATEWAY)

        except RequestException:
            return Response({"error": "No se ha podido conectar con Spotify"},status=status.HTTP_502_BAD_GATEWAY)

        except DatabaseError:
            return Response({"error": "Error al obtener las canciones de la playlist"},status=status.HTTP_500_INTERNAL_SERVER_ERROR)


    def post(self, request, id_usuario, id_playlist):
        try:
            serializer = PlaylistSongSerializer(data=request.data)

            if not serializer.is_valid():
                return Response({"error": serializer.errors},status=status.HTTP_400_BAD_REQUEST)

            playlist = self.get_object(id_usuario, id_playlist)
            id_cancion_spotify = serializer.validated_data["id_cancion_spotify"]

            if PlaylistSong.objects.filter(playlist=playlist, id_cancion_spotify=id_cancion_spotify).exists():
                return Response({"error": "La cancion ya existe en esta playlist"}, status=status.HTTP_409_CONFLICT)

            informacion = obtener_cancion(id_cancion_spotify)
            cancion = serializer.save(playlist=playlist)
            data = PlaylistSongSerializer(cancion).data
            data["nombre_cancion"] = informacion["name"]

            artistas = []

            for artista in informacion["artists"]:
                artistas.append(artista["name"])

            data["artistas"] = artistas
            return Response({"mensaje": "Cancion añadida correctamente","cancion": data}, status=status.HTTP_201_CREATED)

        except HTTPError as error:
            if error.response is not None and error.response.status_code == 404:
                return Response({"error": "La cancion no existe en Spotify"}, status=status.HTTP_404_NOT_FOUND)

            return Response({"error": "Error al consultar Spotify"}, status=status.HTTP_502_BAD_GATEWAY)

        except RequestException:
            return Response({"error": "No se ha podido conectar con Spotify"}, status=status.HTTP_502_BAD_GATEWAY)

        except IntegrityError:
            return Response({"error": "Conflicto al añadir la cancion a la playlist"}, status=status.HTTP_409_CONFLICT)

        except DatabaseError:
            return Response({"error": "Error al añadir la cancion a la playlist"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class PlaylistSongDetailAPIView(APIView):
    def get_object(self, id_usuario, id_playlist):
        return get_object_or_404(Playlist, usuario_id=id_usuario, id=id_playlist)

    def handle_exception(self, exc):
        if isinstance(exc, Http404):
            return Response({"error": "playlist no encontrada"}, status=status.HTTP_404_NOT_FOUND)
        return super().handle_exception(exc)

    def delete(self, request, id_usuario, id_playlist, id_cancion_spotify):
        try:    
            playlist = self.get_object(id_usuario, id_playlist)
            cancion = PlaylistSong.objects.filter(playlist=playlist, id_cancion_spotify=id_cancion_spotify).first()

            if cancion is None:
                return Response({"error": "La cancion no esta en la playlist"}, status=status.HTTP_404_NOT_FOUND)

            cancion.delete()
            return Response({"mensaje": "Cancion eliminada correctamente"}, status=status.HTTP_200_OK)

        except DatabaseError:
            return Response({"error": "Error al eliminar la cancion a la playlist"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)