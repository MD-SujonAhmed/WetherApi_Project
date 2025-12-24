from django.shortcuts import render
import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .utils import get_weather_by_country
# Create your views here.
class CountryListView(APIView):
    def get(self, request):
        url = "https://countriesnow.space/api/v0.1/countries"
        response = requests.get(url)

        if response.status_code == 200:
            return Response(response.json(), status=status.HTTP_200_OK)

        return Response(
            {"error": "Country data fetch failed"},
            status=status.HTTP_400_BAD_REQUEST
        )
        

class CountryWeatherAPIView(APIView):

    def get(self, request, country_name):
        weather = get_weather_by_country(country_name)

        if not weather:
            return Response(
                {"error": "Country not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(weather, status=status.HTTP_200_OK)