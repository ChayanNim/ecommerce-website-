from django.shortcuts import render
from .form import Empform
from .models import Employe
# Create your views here.
def add(request): #यह एक Django view function है।
    empform = Empform() # यहाँ Empform() एक Django Form Class है (जो आपने forms.py में बनाया होगा)।
    return render(request,'add.html',{'empform':empform})
def insert(request):
    if request.method=="POST":
        empform=Empform(request.POST)
        if empform.is_valid():
            empform.save()
            return render(request,'signup.html')
        else:
            return render(request,'add.html')
def show(request):
    employees=Employe.objects.all()
    return render(request,'show.html',{'employees':employees})
def edit(request,eid):
    emp = Employe.objects.get(eid=eid)
    return render(request,'edit.html',{'emp':emp})

def update(request,eid):
    if request.method=="POST":
     emp=Employe.objects.get(eid=eid)
     form = Empform(request.POST,instance=emp)
     if form.is_valid():
        form.save()
        return render(request,'show.html')
     else:
         return render(request,'edit.html', {'emp':emp})
    else:
        return render(request,'edit.html', {'emp':emp})
def delete(request,eid):
    emp=Employe.objects.get(eid=eid)
    emp.delete()
    return render(request,'add.html')   
