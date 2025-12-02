from django import forms
from django.contrib.auth.models import User
from .models import *

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username']
class profileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio']
class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['name', 'subject']
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'teacher']
class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title']
class AssignStudentsForm(forms.Form):
    course = forms.ModelChoiceField(queryset=Course.objects.all())
    students = forms.ModelMultipleChoiceField(
    queryset=Student.objects.all(),
    widget=forms.CheckboxSelectMultiple)
