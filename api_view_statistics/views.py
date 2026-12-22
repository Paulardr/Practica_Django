from django.shortcuts import render
from django.shortcuts import get_object_or_404
from django.http import Http404
from django.db import DatabaseError
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from api_view_users.models import User
from api_view_preferences.models import Preference
from api_view_favorite_artists.models import FavoriteArtist
from api_view_playlists.models import Playlist

class StatisticsAPIView(APIView):
    def get(self, request, id_usuario):
        try:
            user = get_object_or_404(User, pk=id_usuario)
            total_likes = Preference.objects.filter(usuario=user, tipo_preferencia="like").count()
            total_dislikes = Preference.objects.filter(usuario=user, tipo_preferencia="dislike").count()
            total_artistas_favoritos = FavoriteArtist.objects.filter(usuario=user).count()
            total_playlists = Playlist.objects.filter(usuario=user).count()

            estadisticas = {
                "total_likes": total_likes,
                "total_dislikes": total_dislikes,
                "total_artistas_favoritos": total_artistas_favoritos,
                "total_playlists": total_playlists
            }

            return Response({"id_usuario": id_usuario, "estadisticas": estadisticas}, status=status.HTTP_200_OK)

        except Http404:
            return Response({"error": "el usuario no existe"}, status=status.HTTP_404_NOT_FOUND)

        except DatabaseError:
            return Response({"error": "error al obtener las estadisticas del usuario"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)