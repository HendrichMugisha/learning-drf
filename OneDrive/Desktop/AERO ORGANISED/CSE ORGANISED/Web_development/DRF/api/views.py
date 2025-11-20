from django.http import JsonResponse
from django.shortcuts import render
from students.models import Student
from .serializers import StudentSerializer
from rest_framework.response import Response


# Create your views here.
def studentsView(request):
    if request.method == "GET":
        # get all the students from the student table
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        
        return Response()