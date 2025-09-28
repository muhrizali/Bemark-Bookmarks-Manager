from django.shortcuts import render
from django.http import HttpResponse
from .data_test import data_test_main

# Create Testing Data
data_test_main()

# Create your views here.


def index(request):
    return HttpResponse("Hello World! This is Django App!")



# Testing Views

def testing(request):
    test_value = 'BATMAN Static'
    return render(
        request, 
        'bm_web_app/testing/test.html', 
        { 'test_value': test_value }
    )

def testing_dynamic(request, test_num):
    test_value = 'SUPERMAN Dynamic'
    return render(
        request,
        'bm_web_app/testing/testd.html',
        { 'test_value': test_value, 'test_num': test_num }
    )