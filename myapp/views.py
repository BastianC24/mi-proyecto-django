from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return render(request, 'index.html')

def acercade(request):
    return render(request, 'acercade.html')

# Create your views here.
