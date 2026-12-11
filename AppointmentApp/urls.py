from . import views
from django.urls import path, re_path


urlpatterns = [
     # URL de test : http://127.0.0.1:8000/RDV/rendez-vous/annule/
    re_path(r"^rendez-vous/(?P<status>en-attente|confirme|annule)/$", views.rdv_par_statut, name="rdv_par_statut"),
    path('list/appointments/', views.list_appointments_view.as_view(), name='list_appointments'),
    path('add/appointment/', views.add_appointment_view.as_view(), name='add_appointment'),
    path('update/appointment/<int:pk>/', views.update_appointment_view.as_view(), name='update_appointment'),
    path('delete/appointment/<int:pk>/', views.delete_appointment_view.as_view(), name='delete_appointment'),
]
