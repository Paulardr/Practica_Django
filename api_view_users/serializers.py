from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'nombre', 'apellidos', 'email', 'fecha_registro', 'fecha_actualizacion']
        read_only_fields = ['id', 'fecha_registro', 'fecha_actualizacion']

    def validate_email(self, value):
        if not value.lower().endswith("@gmail.com"):
            raise serializers.ValidationError("El formato debe ser @gmail.com")
        return value