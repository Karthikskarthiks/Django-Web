from django.shortcuts import render,redirect
from django.views import View
from .models import *
from .forms import *


class Add_page(View):

    def get(self , request):
        context = {
            'employee_form' : Employee_form()
        }
        return render(request, 'addpage.html',context)
    
    def post(self, request):

        print("from class based post")


        product_add = Employee_form(request.POST, request.FILES)

        if product_add.is_valid():
            product_add.save()

        return redirect('/My_Greet/add/')

class Get_Page(View):

    def get(self,request):
        context ={
            'get_details' : Employees.objects.all()
        }

        return render(request, 'getpage.html', context)
    
class Delete_page(View):

    def get(self, request , id):

        get_details = Employees.objects.get(id=id)
        get_details.delete()

        return redirect('/My_Greet/get/')
    
class Update_page(View):
    
    def get(self,request, id):

        get_details = Employees.objects.get(id=id)
    
        context = {
            'employee_form' : Employee_form(instance=get_details)
        }

        return render(request,'addpage.html', context)
    
    def post(self, request, id):
        get_details = Employees.objects.get(id=id)

        getdetails = Employee_form(request.POST,request.FILES,instance=get_details)

        if getdetails.is_valid():
            getdetails.save()

        return redirect('/My_Greet/get/')



    


        
    