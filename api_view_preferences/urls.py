from django.urls import path
from .views import PreferenceListAPIView, PreferenceDetailAPIView

urlpatterns = [
    path("usuarios/<int:id_usuario>/preferencias", PreferenceListAPIView.as_view(), name="preference_list"),
    path("usuarios/<int:id_usuario>/preferencias/<str:id_cancion_spotify>", PreferenceDetailAPIView.as_view(), name="preference_detail"),
]