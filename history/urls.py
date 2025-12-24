from django.urls import path
from .views import(
    CountryWeatherView,
    UserWetherHistory,
    AdminWeatherHistoryView
)

urlpatterns = [
    # Weather check(history auto save)
    path("countries/<str:country>/weather/",
    CountryWeatherView.as_view(),
    name="country-weather"),
    # User all history
    path("weather/history/",UserWetherHistory.as_view(),name="user-weather-history"),
    # Admin all history
    path("admin/weather/history/",AdminWeatherHistoryView.as_view(),name="admin-weather-histroy"),
 
]
