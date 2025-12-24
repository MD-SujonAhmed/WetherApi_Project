from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from .models import WeatherHistory
from .serializers import WeatherHistorySerializer
from .permissions import IsAdminUserRole
import requests

class CountryWeatherView(APIView):
    # permission_classes = [IsAuthenticated]

    def get(self, request, country):
        api_key = "WEATHER_API_KEY"
        url = f"https://api.openweathermap.org/data/2.5/weather?q={country}&appid={api_key}&units=metric"

        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            WeatherHistory.objects.create(
                user=request.user,
                country=country,
                temperature=data["main"]["temp"],
                weather=data["weather"][0]["description"]
            )

            return Response({
                "country": country,
                "temperature": data["main"]["temp"],
                "weather": data["weather"][0]["description"]
            })

        return Response({"error": "Weather not found"}, status=404)

class UserWetherHistory(APIView):
    # permission_classes=[IsAuthenticated]
    
    
    def get(self,request):
        histories=WeatherHistory.objects.filter(user_id=request.user.id)
        serilizer=WeatherHistorySerializer(histories, many=True)
        return Response(serilizer.data)
    
class AdminWeatherHistoryView(APIView):
    # permission_classes=[IsAuthenticated,IsAdminUserRole]
    
    def get(self,request):
        histories=WeatherHistory.objects.all()
        serializer=WeatherHistorySerializer(histories,many=True)
        return Response(serializer.data)
        