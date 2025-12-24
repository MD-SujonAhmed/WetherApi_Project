
from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api-auth/', include('rest_framework.urls')),
    path('auth/',include('accounts.urls')),
    path('',include('countries.urls')),
    path('',include('history.urls')),
    
]
