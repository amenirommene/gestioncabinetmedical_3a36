from django.contrib import admin
from AccountApp.models import User, Doctor, Patient, Speciality
from django.contrib.auth.admin import UserAdmin
# Register your models here.
@admin.register(User)
class CustomUserAdmin(UserAdmin):
       add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations personnelles', {'fields': ('first_name', 'last_name', 'email')}),
    )

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('licence_number','last_name', 'first_name')
    list_filter = ('speclities',)
    search_fields = ('licence_number', 'last_name', 'first_name')
    ordering = ('last_name',)
    #fields = ()
    fieldsets = (
        ('Compte', {'fields': ('username', 'first_name', 'last_name', 'email')}),
        ('Médecin', {'fields': ('licence_number', 'speclities')}),
    )

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('national_id', 'last_name', 'first_name')
    search_fields = ('national_id', 'last_name', 'first_name')
   # fields = ('username', 'first_name', 'last_name', 'email', 'national_id', 'phone', 'birth_date')
    fieldsets = (
        ('Compte', {'fields': ('username', 'first_name', 'last_name', 'email')}),
        ('Patient', {'fields': ('national_id', 'phone', 'birth_date')}),
    )
@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('-name',)
