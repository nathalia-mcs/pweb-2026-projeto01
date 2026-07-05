from django.shortcuts import render
from .models import Historico, Elenco, Sobre

def index(request):
    return render(request, 'app/index.html')

def visao(request):

    context = {
        "historico": Historico.objects.all()
    }

    return render(request, "app/visao.html", context)

def elenco(request):

    context = {
        "elenco": Elenco.objects.all()
    }

    return render(request, "app/elenco.html", context)

def sobre(request):

    context = {
        "sobre": Sobre.objects.all()
    }

    return render(request, "app/sobre.html", context)