from django.urls import path
from .views import *

urlpatterns = [
    path('teacher/', teacher_dashboard), path('student/', student_dashboard), 
    ]