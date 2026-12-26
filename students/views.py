from django.shortcuts import render, redirect, get_object_or_404
 
from django.http import HttpResponse
 
from .models import Student
 
from .forms import StudentForm
 
 
# HOME PAGE
def home(request):
 
    context = {
        'total_students': Student.objects.count(),
        'total_courses': 4,
        'total_trainers': 3
    }
 
    response = render(request, 'students/home.html', context)
 
    print("TEMPLATE RESPONSE LENGTH:", len(response.content))
 
    return response
 
 
# ABOUT PAGE
def about(request):
 
    return render(request, 'students/about.html')
 
 
# VIEW STUDENTS + SEARCH
def student_list(request):
 
    search = request.GET.get('search', '')
 
    students = Student.objects.all()
 
    if search:
        students = students.filter(name__icontains=search)
 
    context = {
        'students': students,
        'search': search
    }
 
    return render(request, 'students/student_list.html', context)
 
 
# COURSES PAGE
def courses(request):
 
    course_list = [
        {
            'name': 'Python Full Stack',
            'description': 'Learn Python, Django, HTML, CSS and databases.',
            'duration': '4 Months',
            'icon': 'bi-code-slash'
        },
        {
            'name': 'Java Development',
            'description': 'Learn Java, OOP, Spring Boot and SQL.',
            'duration': '5 Months',
            'icon': 'bi-cup-hot'
        },
        {
            'name': 'Data Science',
            'description': 'Learn Python, NumPy, Pandas and Machine Learning.',
            'duration': '6 Months',
            'icon': 'bi-bar-chart-line'
        },
        {
            'name': 'Artificial Intelligence',
            'description': 'Explore AI, ML and intelligent applications.',
            'duration': '6 Months',
            'icon': 'bi-robot'
        }
    ]
 
    context = {
        'courses': course_list
    }
 
    return render(request, 'students/courses.html', context)
 
 
# CREATE - ADD STUDENT
def add_student(request):
 
    if request.method == 'POST':
 
        form = StudentForm(request.POST)
 
        if form.is_valid():
 
            form.save()
 
            return redirect('student_list')
 
    else:
 
        form = StudentForm()
 
    context = {
        'form': form,
        'title': 'Add New Student'
    }
 
    return render(request, 'students/student_form.html', context)
 
 
# UPDATE - EDIT STUDENT
def edit_student(request, pk):
 
    student = get_object_or_404(Student, pk=pk)
 
    if request.method == 'POST':
 
        form = StudentForm(request.POST, instance=student)
 
        if form.is_valid():
 
            form.save()
 
            return redirect('student_list')
 
    else:
 
        form = StudentForm(instance=student)
 
    context = {
        'form': form,
        'title': 'Update Student'
    }
 
    return render(request, 'students/student_form.html', context)
 
 
# DELETE - DELETE STUDENT
def delete_student(request, pk):
 
    student = get_object_or_404(Student, pk=pk)
 
    if request.method == 'POST':
 
        student.delete()
 
        return redirect('student_list')
 
    context = {
        'student': student
    }
 
    return render(
        request,
        'students/student_confirm_delete.html',
        context
    )
    
    
    
    
    
    
    
    
    
    
    
    