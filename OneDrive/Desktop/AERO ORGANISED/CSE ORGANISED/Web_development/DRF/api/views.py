from django.shortcuts import get_object_or_404, render

# Create your views here.
from django.http import JsonResponse
from django.shortcuts import render
from blogs.models import Blog, Comment
from blogs.serializers import BlogSerializer, CommentSerializer
from students.models import Student
from .serializers import StudentSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework import generics, mixins, viewsets

from .serializers import EmployeeSerializer
from employees.models import Employee

from django.http import Http404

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
    
    # put method is for update  the data of the student 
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
    
    # and obviously this is for deletting the datta
    elif request.method == 'DELETE':
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    
    
    # 

class BlogsView(generics.ListCreateAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer

class CommentsView(generics.ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer








# ==================    VIEWSETS ===========

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer


'''
# =============  VIEWSETS =========
class EmployeeViewSet(viewsets.ViewSet):
    def list(self, request):
        queryset = Employee.objects.all()
        serializer = EmployeeSerializer(queryset, many=True)
        
        return Response(serializer.data)
    
    def create(self, request):
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)


    def retrieve(self, request, pk):
        employee = get_object_or_404(Employee, pk= pk)
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data)
'''

"""
# ============= generics =================

# this is used to list all the employees in the db
class Employees(generics.ListCreateAPIView):
    # this grabs all the employees
    queryset = Employee.objects.all()
    
    # this serialises them ready to be served
    serializer_class = EmployeeSerializer
    # the employee serializer was created in the serializers.py

# this is for retrieving a single employee based on the pk
class EmployeeDetail(generics.RetrieveUpdateDestroyAPIView):
    # get all the objects in the db
    queryset = Employee.objects.all()
    # serialise it
    serializer_class = EmployeeSerializer
    # look for the dude with the specific pk
    lookup_field = 'pk'

"""



# ===============   USE OF MIXINS ==========
# class Employees(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
#     # get all the data
#     queryset = Employee.objects.all()
# #   load the already created serializer
#     serializer_class = EmployeeSerializer
    
#     def get(self, request):
#         return self.list(request)
    
#     def post(self, request):
#         return self.create(request)
    
# class EmployeeDetail(mixins.UpdateModelMixin, mixins.RetrieveModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
#     # get all the data
#     queryset = Employee.objects.all()
# #   load the already created serializer
#     serializer_class = EmployeeSerializer
    
#     # ===== get one employee  =====
#     def get(self, request, pk):
#         # this get the single employee
#         return self.retrieve(request, pk)

#     # ==== update the data===== 
#     def put(self, request, pk):
#         return self.update(request, pk)
#     # === destroy the objec ====
    
#     def delete(self, request, pk):
#         return self.destroy(request, pk)
# # ======= this is the stuff of mixins





















# # ========== class based views ===========





# # the class will decid ewhich function to execute according to the request


# class Employees(APIView):
    
#     # the get method is a member function of the function
#     def get(self, request):
#         # get the data
#         employees = Employee.objects.all()
#         # serialise the datta
#         serializer = EmployeeSerializer(employees, many=True)
#         # serve the data
#         return Response(serializer.data, status=status.HTTP_200_OK)
    
#     def post(self, request):
#         # accept the data and deserialise it
#         serializer = EmployeeSerializer(data = request.data)
#         # check if the data is valid
#         if serializer.is_valid():
#             # save it if it is indeed valid
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         # or else
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
# class EmployeeDetail(APIView):
#     # get this student from the database
#     def get_object(self, pk):
#         try:
#             return Employee.objects.get(pk=pk)
#         except Employee.DoesNotExist:
#             raise Http404
    
#     def get(self, request, pk):
#         # get the employee
#         employee = self.get_object(pk)
#         # serialiser
#         serializer = EmployeeSerializer(employee)
#         # serve the data
#         return Response(serializer.data, status=status.HTTP_200_OK)
    
#     # this is the put that will update the datta
#     def put(self, request, pk):
#         # accept the data
#         employee = self.get_object(pk)
#         # serialiser
#         serializer = EmployeeSerializer(employee, #this enables the serialiser know which employee to update
#                                         data= request.data #this then passess int he updated data
#                                         )
#         if serializer.is_valid():
#             # save the data
#             serializer.save()
            
#             return Response(serializer.data, status=status.HTTP_200_OK)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def delete(self, request, pk):
#         # accept the data
#         # get the employee
#         employee = self.get_object(pk)
#         # delete the employees
#         employee.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

    
# ListModelMixin  -- get all of them
# CreateModelMixin --- post
# RetrieveModelMixin  ---get one of them
# UpdateModelMixin   ----- put 
# DestroyModelMixin   --- delete
