from django.shortcuts import render
from django.views.generic import CreateView

from AppointmentApp.forms import AppointmentForm
from AppointmentApp.models import Appointment
from django.urls import reverse_lazy
# Create your views here.
class add_appointment_view(CreateView):
    model = Appointment
    template_name = 'AppointmentApp/add_appointment.html'
    #fields = ['doctor', 'patient', 'appointment_date', 'reason']
    form_class = AppointmentForm
    success_url = reverse_lazy('list_doctors')  # Redirect to a success page after form submission