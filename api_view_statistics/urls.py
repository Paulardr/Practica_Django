from django.urls import path
from .views import StatisticsAPIView

urlpatterns = [
    path("usuarios/<int:id_usuario>/estadisticas", StatisticsAPIView.as_view(), name="user_statistics")
]