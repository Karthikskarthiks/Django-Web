from django.forms import ModelForm
from .models import *

class Employee_form(ModelForm):
    class Meta:
        model = Employees
        fields = '__all__'
