from rest_framework import serializers
from .models import Preference

class PreferenceSerializer(serializers.ModelSerializer):

    class Meta:
        model = Preference
        fields = [
            "id",
            "usuario",
            "id_cancion_spotify",
            "tipo_preferencia",
            "fecha_preferencia",
            "fecha_actualizacion"
        ]

        read_only_fields = [
            "id",
            "usuario",
            "fecha_preferencia",
            "fecha_actualizacion"            
        ]

class UpdatePreferenceSerializer(serializers.ModelSerializer):

    class Meta:
        model = Preference
        fields = ["tipo_preferencia"]