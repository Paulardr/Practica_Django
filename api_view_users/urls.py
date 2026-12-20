from django.urls import path
from .views import UserListAPIView, UserDetailAPIView

urlpatterns = [
    path("usuarios", UserListAPIView.as_view(), name="user_list"),
    path("usuarios/<int:id_usuario>", UserDetailAPIView.as_view(), name="user_detail"),
]