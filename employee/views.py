from django.shortcuts import render, redirect, get_object_or_404
from .models import Employe
from .forms import EmployeForm

# Create your views here.

def list_Employes(request):
    employes=Employe.objects.all()
    return render(request,'employee/list.html',{'employes':employes})

def add_emp(request):
    form=EmployeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("liste")
    return render(request,'employee/formulaire.html',{'form':form})

def modif(request,id) :
    emplo=get_object_or_404(Employe,id=id)
    form=EmployeForm(request.POST or None,instance=emplo)
    if form.is_valid():
        form.save()
        return redirect("liste")
    return render(request,'employee/formulaire.html',{'form':form})

def delete (request,id):
    emplo=get_object_or_404(Employe,id=id)
    if request.method=="POST":
        emplo.delete()
        return redirect("liste")
    return render(request,'employee/confirmer.html',{'employe':emplo})
     