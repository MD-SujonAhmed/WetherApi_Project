from django.db import models
from django.conf import settings
# Create your models here.
class WeatherHistory(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="weather_histories"
    )
    country = models.CharField(max_length=100)
    temperature = models.FloatField()
    weather = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - {self.country}"

