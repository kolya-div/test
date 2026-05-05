from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse


def test(request):
    return HttpResponse('hello django')


def kolya(request):
    return HttpResponse('salom ')

def dil(request):
    return HttpResponse('aspan')