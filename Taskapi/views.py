from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login 
from .models import Task
# Create your views here.

def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        password2 = request.POST.get("password2")
        
        if password != password2:
            messages.error(request, "Password do not match")
        elif User.objects.filter(username = username).exists():
            messages.error(request, "Username already taken")
        else:
            User.objects.create_user(username=username, password=password)
            messages.success(request,"Account created successfully")
            return redirect("login")



    return render(request,'signup.html')
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user:
            login(request,user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")
        
    return render(request, "login.html")

def dashboard_view(request):
    tasks = Task.objects.all()
    return render(request,"dashboard.html",{"tasks":tasks})

def add_task(request):
    if request.method == "POST":
        task_name = request.POST.get("task")
        if task_name:
            Task.objects.create(name = task_name)
            messages.success(request,"Task Added Successfully")
        return redirect("home")
    
    return redirect("home")

def update_task(request,sno):
    task = get_object_or_404(Task,Sno=sno)

    if request.method == "POST":
        new_name = request.POST.get("task")
        task.name = new_name
        task.save()
        messages.success(request,"Task Updated Successfully")
        return redirect("home")
    return render(request,"update.html",{"task":task})

def delete_task(request,sno):
    task = get_object_or_404(Task,Sno=sno)
    task.delete()
    messages.success(request,"Task Deleted Successully")
    return redirect("home")


        







