from django.urls import path
from .views import CountryListView,CountryWeatherAPIView
urlpatterns = [
    path('countries/',CountryListView.as_view(),name='countreis'),
    path("countries/<str:country_name>/weather/",CountryWeatherAPIView.as_view())
]
