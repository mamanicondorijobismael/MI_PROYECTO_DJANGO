from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def inicio(request):
    return HttpResponse("¡Bienvenido a la pagina de un inicio!")

def perro(request):
    return HttpResponse("Guau, guaa")

def gato(request):
    return HttpResponse("Miau, miau")