from django.db import models
from api_view_users.models import User

class FavoriteArtist(models.Model):

    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    id_artista_spotify = models.CharField(max_length=100)
    fecha_agregado = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["usuario", "id_artista_spotify"],
                name="unique_user_favorite_artist"
            ),
        ]    
