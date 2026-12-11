from django.shortcuts import render
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from AppointmentApp.forms import AppointmentForm
from AppointmentApp.models import Appointment
from django.urls import reverse_lazy
# Create your views here.
#=========================FBV========================
STATUS_LIST = {
    "en-attente": Appointment.Status.PENDING,
    "confirme": Appointment.Status.CONFIRMED,
    "annule": Appointment.Status.CANCELLED,
}

def rdv_par_statut(request, status):
    appointments = (
        Appointment.objects.filter(status=STATUS_LIST[status])
        .select_related("doctor", "patient")
    )
    return render(request, "AppointmentApp/rdv_list.html", {"appointments": appointments, "status": status})
#========================CBV========================
class list_appointments_view(ListView):
    queryset = Appointment.objects.all().select_related('doctor', 'patient').order_by('-appointment_date')
    template_name = 'AppointmentApp/list_appointments.html'
    context_object_name = 'listappointments'
class add_appointment_view(CreateView):
    model = Appointment
    template_name = 'AppointmentApp/add_appointment.html'
    #fields = ['doctor', 'patient', 'appointment_date', 'reason']
    form_class = AppointmentForm
    success_url = reverse_lazy('list_doctors')  # Redirect to a success page after form submission
class update_appointment_view(UpdateView):
    model = Appointment
    template_name = 'AppointmentApp/update_appointment.html'
    fields = ['appointment_date', 'reason']
    #form_class = AppointmentForm
    success_url = reverse_lazy('list_appointments')  # Redirect to a success page after form submission
class delete_appointment_view(DeleteView):
    model = Appointment
    template_name = 'AppointmentApp/confirm_delete_appointment.html'
    success_url = reverse_lazy('list_appointments')  # Redirect to a success page after deletion