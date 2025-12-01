
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # webapp endpoint
    path('students/', include("students.urls")),
    
    # this will forward all the urls that start with api/v1 to the api app
    path('api/v1/', include("api.urls")),
]

# web app endpoints ----  accessed by browser
# api endpoints ----  only accessed programatically


