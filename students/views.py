from django.http import HttpResponse

from django.shortcuts import render

from django.shortcuts import render, redirect
from .models import Student

def home(request):
    return render(request, 'home.html')


def register(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        department = request.POST.get('department')

        Student.objects.create(
            name=name,
            email=email,
            phone=phone,
            department=department
        )

        return redirect('home')

    return render(request, 'register.html')


def student_list(request):

    students = Student.objects.all()

    return render(
        request,
        'student_list.html',
        {'students': students}
    )


def edit_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == 'POST':

        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.phone = request.POST.get('phone')
        student.department = request.POST.get('department')

        student.save()

        return redirect('student_list')

    return render(
        request,
        'edit.html',
        {'student': student}
    )


def delete_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == 'POST':
        student.delete()

    return redirect('student_list')