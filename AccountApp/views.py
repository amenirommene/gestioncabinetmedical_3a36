from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import DetailView, ListView


from AccountApp.models import Doctor
# Create your views here.
def bonjourf(request,name):
    return HttpResponse(f"Bonjour, {name}!")

def list_doctors(request): 
    doctors = Doctor.objects.all()
    return render(request, 'AccountApp/list_doctors.html',{'var1':'youssef','var2':'ahmed', 'listdoctors': doctors})

def detail_doctor(request,doctor_id): 

    doctor=Doctor.objects.get(id=doctor_id)
    return render(request, 'AccountApp/detail_doctor.html',{'medecin':doctor})


#=====================================Classe générique: CBV================================
class list_doctors_view(ListView):
    #model=Doctor
    queryset=Doctor.objects.all().order_by('-first_name')
    template_name='AccountApp/list_doctors.html'
    context_object_name='listdoctors'
    
class details_doctor_view(DetailView):
    model=Doctor
    template_name='AccountApp/detail_doctor.html'
    context_object_name='medecin'