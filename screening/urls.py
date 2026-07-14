from django.urls import path
from . import views


urlpatterns = [

    path(
        'match/',
        views.match_resume,
        name='match_resume'
    ),

]