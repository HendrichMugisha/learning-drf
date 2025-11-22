from rest_framework import serializers
from students.models import Student
from employees.models import Employee



# this is the student serializer
class StudentSerializer(serializers.ModelSerializer):
    # here we are telling the serialiser which model to use
    class Meta:
        model = Student
        # this is for all the fields to be serialised
        fields = "__all__"
        
# ==== THE EMPLOYEE SERIALIZER ===========

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = "__all__"