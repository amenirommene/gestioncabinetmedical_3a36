
from . import views
from django.urls import path
urlpatterns = [
    path('bonjour/',views.bonjourf,name='bonjour'),
]