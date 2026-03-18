from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout


def Login_page(request):

    context = {
        "error":""
    }

    if request.method == 'POST':

        print(request.POST)

        user =authenticate(username = request.POST['username'],password = request.POST['password'])

        print(user)

        if user is not None:
            login(request,user)

            return redirect('/My_Greet/add/')
        
        else:
            context = {
                "error":"Invalid Username or Password !"
            }
           
            
            return render(request,'login.html',context)


    return render(request,'login.html',context)

def Logoutpage(request):

    logout(request)
    return redirect('/')