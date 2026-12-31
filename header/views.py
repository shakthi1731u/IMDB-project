from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def Greetings(request):
    return HttpResponse("Hi, this is empty website")
    