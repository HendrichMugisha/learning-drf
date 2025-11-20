
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # webapp endpoint
    path('students/', include("students.urls")),
    
    
    # api endpoints
    path('api/v1/', include("api.urls")),
]
# web app endpoints ----  accessed by browser
# api endpoints ----  only accessed programatically


