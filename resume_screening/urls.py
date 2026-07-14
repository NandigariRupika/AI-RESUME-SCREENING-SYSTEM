from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render


def home(request):
    return render(request, 'home.html')


urlpatterns = [

    path('admin/', admin.site.urls),

    # Home page
    path('', home, name='home'),

    # Apps
    path(
        'resumes/',
        include('resumes.urls')
    ),

    path(
        'jobs/',
        include('jobs.urls')
    ),

    path(
        'screening/',
        include('screening.urls')
    ),

]