from django.shortcuts import render, redirect
from .models import Student

def index(request):
    students = Student.objects.all()
    return render(request, 'index.html', {'students': students})


def add(request):
    if request.method == "POST":
        name = request.POST.get('name')
        age = request.POST.get('age')

        Student.objects.create(
            name=name,
            age=age
        )
        return redirect('index')

    return render(request, 'form.html')


def edit(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST.get('name')
        student.age = request.POST.get('age')
        student.save()
        return redirect('index')

    return render(request, 'form.html', {'data': student})


def delete(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('index')