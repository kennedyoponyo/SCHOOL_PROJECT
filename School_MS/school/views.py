from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from .models import *
from .forms import *

# Create your views here.
def Home(request):
    return render (request,'school/index.html')

def create_profile(request):
    if request.method == "POST":
        user_form = UserForm(request.POST)
        profile_form = profileForm(request.POST)
        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save()
            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()
            messages.success(request, "Profile created successfully!")
            return redirect("show-data")
    else:
        user_form = UserForm()
        profile_form = profileForm()
    return render(request, "school/create_profile.html", {"user_form": user_form,"profile_form": profile_form})


def create_teacher(request):
    if request.method == "POST":
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Teacher created!")
            return redirect("show-data")
    else:
        form = TeacherForm()
    return render(request, "school/create_teacher.html", {"form": form})


def create_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student created!")
            return redirect("show-data")
    else:
        form = StudentForm()
    return render(request, "school/create_student.html", {"form": form})


def create_course(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Course created!")
            return redirect("show-data")
    else:
        form = CourseForm()
    return render(request, "school/create_course.html", {"form": form})


def assign_students(request):
    if request.method == "POST":
        form = AssignStudentsForm(request.POST)
        if form.is_valid():
            course = form.cleaned_data["course"]
            students = form.cleaned_data["students"]
            course.students.set(students)
            messages.success(request, "Students assigned to course!")
            return redirect("show-data")
    else:
            form = AssignStudentsForm()
    return render(request, "school/assign_students.html", {"form": form})


def show_data(request):
    teachers = Teacher.objects.all()
    students = Student.objects.all()
    courses = Course.objects.all()
    context = {
        "teachers": teachers,
        "students": students,
        "courses": courses,
    }
    return render(request, "school/show_data.html", context)