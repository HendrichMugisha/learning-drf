from django.urls import include, path
from . import views
from rest_framework.routers import DefaultRouter

# create a router object
router = DefaultRouter()
router.register('employees', views.EmployeeViewSet, basename='employee')

# this is where the forwarded api/v1/ urls are received
urlpatterns =[
    # these were implemented using tthe function based views
    path('students/', views.studentsView),

    path('students/<int:pk>/', views.StudentDetailView),
    
    # .as_view() means it is a class based view
    
    # ============= claass based views=========
    
    # # this is for fetching all the employees
    # path('employees/', views.Employees.as_view()),
    
    # # this is for fetching a specific employee based on the id
    # path('employees/<int:pk>/', views.EmployeeDetail.as_view())

        # ====== use of routers =========
   path('', include(router.urls)),
        
        # ====== this is for the blogs=======
    path('blogs/', views.BlogsView.as_view()),
    path('comments/', views.CommentsView.as_view()),


]