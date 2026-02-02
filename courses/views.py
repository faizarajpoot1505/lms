from django.shortcuts import render
from .models import Course

# Create your views here.
def teacher_dashboard(request):
    courses = Course.objects.filter(teacher=request.user)
    return render(request, 'teacher.html', {'courses': courses})

def student_dashboard(request): 
    courses = Course.objects.all()
    return render(request, 'student.html', {'courses': courses})

