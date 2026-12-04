from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def bonjourf(request):
    return HttpResponse("Bonjour")