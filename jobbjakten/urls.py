from django.contrib import admin
from django.urls import path
from jobs.views import home, vanta_lista, lagg_till from jobs.views import home, vanta_lista,lagg_till 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('vanta/', vanta_lista, name='vanta_lista'),
     path('lagg-till/', lagg_till, name='lagg_till'),
]
