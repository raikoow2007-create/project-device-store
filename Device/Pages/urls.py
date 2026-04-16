from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='pages_home'),
    path('privacy/', views.privacy, name='privacy'),
    path('aboutus/', views.aboutus, name='aboutus'),
]
