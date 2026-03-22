from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def inicio(request):
    return HttpResponse("Hola mi nombre es Job Ismael Mamani Condori")

def perro(request):
    return HttpResponse("Guau, guaa")

def gato(request):
    return HttpResponse("Miau, miau")