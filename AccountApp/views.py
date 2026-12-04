from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def bonjourf(request,name):
    return HttpResponse(f"Bonjour, {name}!")

def list_doctors(request):
    from AccountApp.models import Doctor
    doctors = Doctor.objects.all()
    return render(request, 'AccountApp/list_doctors.html',{'var1':'youssef','var2':'ahmed', 'listdoctors': doctors})