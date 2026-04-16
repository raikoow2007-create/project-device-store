from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.models import User 
from django.contrib import messages

from .forms import UserLoginForm, UserRegisterForm, UserProfileForm
from django.contrib.auth.decorators import login_required

def sign_up_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created!')
            return redirect('sign-in')
    else:
        form = UserRegisterForm()

    return render(request, 'User/sign-up.html', {'form': form})


def sign_in_view(request):
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('index')
    else:
        form = UserLoginForm()

    return render(request, 'User/sign-in.html', {'form': form})

@login_required
def profile(request):
    if request.method == 'POST':
        form = UserProfileForm(instance=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('User:profile')
    else:
        form = UserProfileForm(instance=request.user)

    return render(request, 'User/profile.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('index')
