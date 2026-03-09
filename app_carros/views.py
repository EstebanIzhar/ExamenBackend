from django.shortcuts import render, redirect
from .models import auto
from .forms import autoForms

# Create your views here.

def add_auto(request):
    if request.method == 'POST':
        form = autoForms(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_autos')
    else:
        form = autoForms()
    return render(request, 'autos/agregar.html', {'form': form})

def lista_auto(request):
    autos = auto.objects.all()
    return render(request, 'autos/lista.html',{'autos': autos})