from django.shortcuts import render, HttpResponse

# Create your views here.

def index(request):
    return HttpResponse('<h1>Hola Lizet Silva Gpo. 5-J</h1>')