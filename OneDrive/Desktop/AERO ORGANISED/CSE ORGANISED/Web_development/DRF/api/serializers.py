from rest_framework import serializers
from students.models import Student
from employees.models import Employee

# serialiser simply converts the data in the db into json to be sent to the user
# at the same time it can convert the json received back into database data for storage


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
        # we tell the serialiser that we want to serialise the data in the employee model
        model = Employee
        # and that we want to serialize all the fields
        fields = "__all__"