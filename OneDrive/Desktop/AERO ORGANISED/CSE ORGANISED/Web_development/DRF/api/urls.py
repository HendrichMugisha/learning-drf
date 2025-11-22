from django.urls import include, path
from . import views

urlpatterns =[
    
    path('students/', views.studentsView),

    path('students/<int:pk>/', views.StudentDetailView),
    
    # .as_view() means it is a class based view
    path('employees/', views.Employees.as_view()),
    
    path('employees/<int:pk>/', views.EmployeeDetail.as_view())

]