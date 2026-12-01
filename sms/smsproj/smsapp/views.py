from django.shortcuts import render
from .models import Student,Marks

# Create your views here.

def add_student(request):
    if request.method == "POST":
        roll = request.POST.get('roll')
        name = request.POST.get('name')
        age = request.POST.get('age')
        course = request.POST.get('course')

        Student.objects.create(
            roll=roll,
            name=name,
            age=age,
            course=course,
        )

    return render(request, 'add_student.html')

def add_marks(request):
    if request.method == "POST":
        roll = request.POST.get('roll')
        student = Student.objects.get(roll=roll)
        english = request.POST.get('english')
        telugu = request.POST.get('telugu')
        maths = request.POST.get('maths')
        science = request.POST.get('science')

        Marks.objects.create(
            student=student,
            english=english,
            telugu=telugu,
            maths=maths,
            science =science,
        )

    return render(request, 'add_marks.html')

def view_student(request):
    student = None
    marks = None
    if request.method == "POST":
        roll = request.POST.get('roll')
        try:
            student = Student.objects.get(roll=roll)
            marks = Marks.objects.get(student=student)
        except:
            student = None
            marks = None
    return render(request, 'view_student.html', {'student':student,'marks':marks})

def base(request):
    return render(request, 'base.html')
