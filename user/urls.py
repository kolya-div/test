from django.urls import path
from .views import test, kolya, dil

urlpatterns = [
    path('test/',test),
    path('kolya/',kolya),
    path('dil/',dil)
]