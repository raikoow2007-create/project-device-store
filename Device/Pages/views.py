from django.shortcuts import render
from django.contrib.auth.decorators import login_required

def index(request):
    return render(request, 'products/index.html')

@login_required
def privacy(request):
    return render(request, 'pages/privacy.html')

@login_required
def aboutus(request):
    return render(request, 'pages/aboutus.html')