from django.urls import path
from main.views import index

urlspattterns = [
    path('', index, name='index')
]