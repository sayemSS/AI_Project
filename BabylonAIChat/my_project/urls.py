
from django.contrib import admin
from django.urls import path
from django.urls import path, include
from my_project.view import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('my_app.urls')),
    path('', chatbot_page, name='chatbot_page'),

]
