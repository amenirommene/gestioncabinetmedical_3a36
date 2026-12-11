from . import views
from django.urls import path


urlpatterns = [
    path('add/appointment/', views.add_appointment_view.as_view(), name='add_appointment'),
]
