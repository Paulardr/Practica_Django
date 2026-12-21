from rest_framework import serializers
from .models import FavoriteArtist

class FavoriteArtistSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteArtist
        fields = [
            "id",
            "usuario",
            "id_artista_spotify",
            "fecha_agregado"
        ]

        read_only_fields = [
            "id",
            "usuario",
            "fecha_agregado"           
        ]