from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def students(request):
    # this will go to the browser 
    students = [
        {'id': 1, 'name': "mark", 'age': 25}
    ]
    return HttpResponse(students)