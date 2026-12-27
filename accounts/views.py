from django.shortcuts import render,redirect
from django.views import View
from .forms import RegisterForm,LoginForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout

# Create your views here.
class AccountView(View):
    def get(self,request):
        emptyform=RegisterForm()
        return render (request,'accounts/register.html',{'form':emptyform})
    def post(self,request):
        dataform=RegisterForm(request.POST)
        if dataform.is_valid()==True:
            uname=dataform.cleaned_data['username']
            pwd=dataform.cleaned_data['password']
            email=dataform.cleaned_data['email']
            userobj=User.objects.create(username=uname,password=pwd,email=email)
            userobj.set_password(pwd)
            userobj.save()
            return redirect ('loginurl')

        else:
            return render(request,'accounts/register.html',{'form':dataform})

class LoginView(View):
    def get(self,request):
       emptyform=LoginForm()
       return render(request,'accounts/login.html',{'form':emptyform})
    def post(self,request):
        dataform = LoginForm(request.POST)
        if dataform.is_valid()==True:
            uname=dataform.cleaned_data['username']
            pwd=dataform.cleaned_data['password']
            userobj=authenticate(request,username=uname,password=pwd)
            if userobj is None:
                return redirect('loginurl')
            else:
                login(request,user=userobj)
                return redirect('home')

        else:
         return render(request,'accounts/login.html',{'form':dataform})
    
