from django.contrib import admin
from AppointmentApp.models import Appointment
# Register your models here.

#@admin.action(description='Confirmer les rendez-vous sélectionnés')
#def confirm_appointments(self, request, queryset):
#   queryset.update(status=Appointment.Status.CONFIRMED)
   


#@admin.action(description='Annuler les rendez-vous sélectionnés')
#def cancel_appointments(self, request, queryset):
#    queryset.update(status=Appointment.Status.CANCELLED)
   

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        "appointment_date", "doctor__first_name", "patient",
        "status", "duration_minutes", 
       # "doctor_confirmed_minutes_today",
    )
    list_per_page = 10
    ordering = ('appointment_date',)
   # list_filter = ("status", "doctor")
    # autocomplete marche avec manytomanyfield, onetone and foreignkey
    autocomplete_fields = ["doctor", "patient"]
   # search_fields = ["patient__last_name", "patient__national_id", "doctor__last_name", "doctor__license_number"]
    #auton_now_add et auto_now sinon je ne peux pas les afficher dans un form => erreur
   # readonly_fields = ("created_at", "updated_at") 
   # actions = [confirm_appointments, cancel_appointments]
    #fieldsets = (
    #    ("Participants", {"fields": ("doctor", "patient")}),
    #    ("Planification", {"fields": ("appointment_date", "duration_minutes", "status")}),
    #    ("Dossier", {"fields": ("reason", "prescription")}),
    #    ("Suivi", {"fields": ("created_at", "updated_at")}),
   #)


