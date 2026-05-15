from django.shortcuts import render, redirect
from .forms import loginForm, RegisterForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

def index(request):
    return render(request, 'project/index.html')

def loginUser(request):
    if request.method == 'POST':
        form = loginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('name')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('index')
            else:
                return render(request, 'project/login.html', {'form': form, 'error': 'No user'})
        else:
            return render(request, 'project/login.html', {'form': form, 'error': 'NOT VALID'})
    else:
        form = loginForm()
        return render(request, 'project/login.html', {'form': form})

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('name')
            password = form.cleaned_data.get('password')
            checkPassword = form.cleaned_data.get('checkPassword')
            if checkPassword == password:
                user = User.objects.create_user(username=username, password=password)
                login(request, user)
                return redirect('index')
            else:
                return render(request, 'project/register.html', {'form': form, 'error': 'Password do not match'})
        else:
            return render(request, 'project/register.html', {'form': form, 'error': 'Password is not valid'})
    else:
        form = RegisterForm()
        return render(request, 'project/register.html', {'form': form})

def logoutUser(request):
    logout(request)
    return redirect('index')