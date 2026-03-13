from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def students(request):
    return HttpResponse("<h1>This is students page</h1>")