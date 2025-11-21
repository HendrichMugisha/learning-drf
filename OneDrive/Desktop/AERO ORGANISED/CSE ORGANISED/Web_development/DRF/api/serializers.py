from rest_framework import serializers
from students.models import Student

class StudentSerializer(serializers.ModelSerializer):
    # here we are telling the serialiser which model to use
    class Meta:
        model = Student
        # this is for all the fields to be serialised
        fields = "__all__"