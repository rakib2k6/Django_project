from django.shortcuts import render
from django.http import HttpResponse


def user_basic_info(request):
    return render(request,'user_basic_info.html')
