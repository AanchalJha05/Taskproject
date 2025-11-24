"""
URL configuration for Task project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from Taskapi.views import signup_view,login_view,dashboard_view,add_task,update_task,delete_task

urlpatterns = [
    path('admin/', admin.site.urls),
    path('signup/',signup_view,name ='signup'),
    path('login/', login_view, name = 'login'),
    path('dashboard/',dashboard_view, name = "home"),
    path('add_task/', add_task,name = 'add_task'),
    path('Update/<int:sno>/',update_task,name = 'update_task'),
    path('delete/<int:sno>/',delete_task,name = 'delete_task'),
]
