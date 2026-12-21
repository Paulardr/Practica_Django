from django.db import models
from api_view_users.models import User

class Preference(models.Model):

    TIPOS_DE_PREFERENCIA = [("like", "Like"),("dislike", "Dislike"),]
    usuario = models.ForeignKey(User,on_delete=models.CASCADE)
    id_cancion_spotify = models.CharField(max_length=100)
    tipo_preferencia = models.CharField(max_length=7,choices=TIPOS_DE_PREFERENCIA)
    fecha_preferencia = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["usuario", "id_cancion_spotify"],
                name = "unique_user_song_preference"
            ),
            models.CheckConstraint(
                condition=models.Q(tipo_preferencia__in=["like", "dislike"]),
                name="valid_preference_type"
            ),
        ]
