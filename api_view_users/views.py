from django.shortcuts import render
from rest_framework.views import APIView
from .models import User
from .serializers import UserSerializer
from rest_framework.response import Response
from rest_framework import status
from django.db import DatabaseError, IntegrityError
from django.shortcuts import get_object_or_404
from django.http import Http404

def gestion_errores_validacion(serializer):
    for error in serializer.errors.get("email", []):
        if error.code == "unique":
            return Response({"error": "El email ya está registrado"}, status=status.HTTP_409_CONFLICT)

    return Response({"error": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

class UserListAPIView(APIView):
    def get(self, request):
        try:
            users = User.objects.all()
            data = UserSerializer(users, many=True).data
            return Response({"Lista de usuarios": data}, status=status.HTTP_200_OK)

        except DatabaseError:
            return Response({"error": "Error al obtener la lista de usuarios"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def post(self, request):
        try:
            serializer = UserSerializer(data=request.data)
            if not serializer.is_valid():
                return gestion_errores_validacion(serializer)
            user = serializer.save()
            return Response({"mensaje": "Usuario creado correctamente", "id_usuario": user.id}, status=status.HTTP_201_CREATED)

        except IntegrityError:
            return Response({"error": "El email ya esta registrado"}, status=status.HTTP_409_CONFLICT)

        except DatabaseError:
            return Response({"error": "Error al registrar el usuario"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class UserDetailAPIView(APIView):    
    def get_object(self, id_usuario):
        return get_object_or_404(User,pk=id_usuario)

    def handle_exception(self, exc):
        if isinstance(exc, Http404):
            return Response({"error": "Usuario no encontrado"}, status=status.HTTP_404_NOT_FOUND)

        return super().handle_exception(exc)


    def get(self, request, id_usuario):
        try:
            user = self.get_object(id_usuario)
            data = UserSerializer(user).data
            return Response({"usuario": data}, status=status.HTTP_200_OK)

        except DatabaseError:
            return Response({"error": "Error al obtener el usuario"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


    def put(self, request, id_usuario):
        try:
            user = self.get_object(id_usuario)
            serializer = UserSerializer(user, data=request.data)

            if not serializer.is_valid():
                return gestion_errores_validacion(serializer)

            serializer.save()

            return Response({"mensaje": "Usuario actualizado correctamente"}, status=status.HTTP_200_OK)

        except IntegrityError:
            return Response({"error": "El email ya esta registrado"}, status=status.HTTP_409_CONFLICT)
        
        except DatabaseError:
            return Response({"error": "Error al actualizar el usuario"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

                
    def delete(self, request, id_usuario):
        try:
            user = self.get_object(id_usuario)
            user.delete()

            return Response({"mensaje": "Usuario eliminado correctamente"}, status=status.HTTP_200_OK)

        except DatabaseError:
            return Response({"error": "Error al eliminar el usuario"},status=status.HTTP_500_INTERNAL_SERVER_ERROR)