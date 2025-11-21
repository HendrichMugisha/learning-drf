from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from django.shortcuts import render
from students.models import Student
from .serializers import StudentSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view

# this only allows the get request
@api_view(['GET', 'POST'])
def studentsView(request):
    
    # if the request method from the browser
    if request.method == "GET":
        # get all the students from the student table
        students = Student.objects.all()
        # many= true means there mighht be multiple students
        serializer = StudentSerializer(students, many=True)
    
    # this status means success
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        # passs the data to the serialiser
        serializer = StudentSerializer(data = request.data)
        
        # check validity
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print(serializer.errors)
        return  Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ============ getting a single student from the db ==========
@api_view(['GET', 'PUT', 'DELETE' ])
def StudentDetailView(request, pk):
    # try to get the student
    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        # if the student aint around
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    # if someone is trying to get the page
    if request.method == 'GET':
        
        serializer = StudentSerializer(student)
        
        # this literally passes the serialised data to the frontend
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'PUT':
        # accept the data 
        serializer = StudentSerializer(
                                    student, #passing in the student updates the current student 
                                       data= request.data)
        if serializer.is_valid():
            serializer.save()
            # this is after savint the serializer
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
    elif request.method == 'DELETE':
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)