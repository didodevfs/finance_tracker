from django.shortcuts import render

def index(request):
    return render(request, 'main/index.html')

def add_income(request):
    return render(request, 'main/add-income.html')

def add_outcome(request):
    return render(request, 'main/add-outcome.html')