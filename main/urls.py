from django.urls import path
from main.views import index, add_income, add_outcome

urlpatterns = [
    path('', index, name='index'),
    path('add-income', add_income, name='add-income'),
    path('add-outcome', add_outcome, name='add-outcome'),
]