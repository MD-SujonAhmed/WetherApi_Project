from rest_framework import serializers
from.models import WeatherHistory

class WeatherHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model=WeatherHistory.objects.all()
        fields=[
            "country",
            "temperature",
            "weather",
            "created_at"
        ]