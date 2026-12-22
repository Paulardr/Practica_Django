from rest_framework import serializers
from .models import Playlist, PlaylistSong

class PlaylistSerializer(serializers.ModelSerializer):

    class Meta:
        model = Playlist
        fields = [
            "id",
            "usuario",
            "nombre",
            "descripcion",
            "fecha_creacion",
            "fecha_actualizacion"
        ]

        read_only_fields = [
            "id",
            "usuario",
            "fecha_creacion",
            "fecha_actualizacion"
        ]

class PlaylistSongSerializer(serializers.ModelSerializer):

    class Meta:
        model = PlaylistSong
        fields = [
            "id",
            "playlist",
            "id_cancion_spotify",
            "fecha_agregado"
        ]

        read_only_fields = [
            "id",
            "playlist",
            "fecha_agregado"
        ]