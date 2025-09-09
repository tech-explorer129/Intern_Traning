"""
URL configuration for myApp project.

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
from .views import register
from django.http import JsonResponse,HttpResponse
#from django.shortcuts import render

#view
# def user_detail(request) :
   #render (request, <filename>) 
   #return HttpResponse("<h1> Hello ji<h1>")
   #return JsonResponse({"name":"rohan","age":45})

def homepage(request) :
    return HttpResponse("<h1>i am home page</h1> ")

urlpatterns = [
    path('', homepage ),
    path('register/', register)
   #path('user/',user_detail)];
]
#http://localhost:8000/account/dashboard