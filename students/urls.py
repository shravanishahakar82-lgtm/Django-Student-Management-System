
from django.urls import path
 
from . import views
 
 
urlpatterns = [
 
    # Existing Pages
    path('', views.home, name='home'),
 
    path('about/', views.about, name='about'),
 
    path('students/', views.student_list, name='student_list'),
 
    path('courses/', views.courses, name='courses'),
 
 
    # Day 4 - CRUD Operations
 
    # Create Student
    path('students/add/', views.add_student, name='add_student'),
 
    # Update Student
    path(
        'students/<int:pk>/edit/',
        views.edit_student,
        name='edit_student'
    ),
 
    # Delete Student
    path(
        'students/<int:pk>/delete/',
        views.delete_student,
        name='delete_student'
    ),
 
]