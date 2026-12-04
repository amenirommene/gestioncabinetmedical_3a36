
from . import views
from django.urls import path
urlpatterns = [
    path('bonjour/<str:name>/', views.bonjourf, name='bonjour'),
    path('doctors/', views.list_doctors, name='list_doctors')
]