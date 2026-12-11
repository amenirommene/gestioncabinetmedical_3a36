
from . import views
from django.urls import path
urlpatterns = [
    path('bonjour/<str:name>/', views.bonjourf, name='bonjour'),
    path('doctors/', views.list_doctors, name='list_doctors'),
    path('doctor/details/<int:doctor_id>',views.detail_doctor,name="detaildoctor_route"),
    path('doctor/details/<int:doctor_id>/appointments/', views.detail_doctor_appointments, name='detail_doctor_appointments'),
    path('doctor/listview', views.list_doctors_view.as_view(), name='list_doctors_cbv'),
    path('doctor/detailview/<int:pk>', views.details_doctor_view.as_view(), name='detail_doctor_cbv')
]