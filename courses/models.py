from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, related_name='courses')

    def __str__(self):
        return self.title


class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=200)
    content = models.TextField()

    def __str__(self):
        return self.title
    
    
class Quiz(models.Model):
    lesson = models.OneToOneField(Lesson, on_delete=models.CASCADE)
    question = models.CharField(max_length=500)
    option1 = models.CharField(max_length=200)
    option2 = models.CharField(max_length=200)
    correct_answer = models.IntegerField(help_text="1 for Option 1, 2 for Option 2")


class Enrollment(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    is_completed = models.BooleanField(default=False)

    class Meta:
        unique_together = ('student', 'course')


class Progress(models.Model):
     student = models.ForeignKey(User, on_delete=models.CASCADE) 
     lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE) 
     completed = models.BooleanField(default=False)  

class QuizResult(models.Model): 
    student = models.ForeignKey(User, on_delete=models.CASCADE) 
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE) 
    answer = models.CharField(max_length=100)  