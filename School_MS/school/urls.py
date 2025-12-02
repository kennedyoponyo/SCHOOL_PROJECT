from django.urls import path
from . import views


urlpatterns = [
    path('',views.Home,name='home'),
    path("profile/", views.create_profile, name="create-profile"),
    path("teacher/", views.create_teacher, name="create-teacher"),
    path("student/", views.create_student, name="create-student"),
    path("course/", views.create_course, name="create-course"),
    path("assign/", views.assign_students, name="assign-students"),
    path("show/", views.show_data, name="show-data"),
]