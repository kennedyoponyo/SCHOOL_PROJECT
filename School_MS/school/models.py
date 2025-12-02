from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Profile(models.Model):
 user = models.OneToOneField(User, on_delete=models.CASCADE)
 bio = models.CharField(max_length=200)

 def __str__(self):
    return self.user.username
 
class Teacher(models.Model):
 name = models.CharField(max_length=100)
 subject = models.CharField(max_length=100)

 def __str__(self):
    return self.name
 
class Student(models.Model):
 name = models.CharField(max_length=100)
 teacher = models.ForeignKey(Teacher,
on_delete=models.CASCADE,related_name="students")
 
 def __str__(self):
    return self.name
 
class Course(models.Model):
 title = models.CharField(max_length=100)
 students = models.ManyToManyField(Student, related_name="courses")

 def __str__(self):
    return self.title
