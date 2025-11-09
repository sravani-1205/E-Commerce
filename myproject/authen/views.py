from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate

# Create your views here.
def register_(request):
    if request.method =='POST':
        user_name = request.POST['username']
        first_name = request.POST['firstname']
        last_name = request.POST['lastname']
        email = request.POST['email']
        password = request.POST['password']
        
        user = User.objects.create(username = user_name,first_name = first_name,last_name = last_name,email = email)

        user.set_password(password)
        user.save()

        return redirect('login')
    return render(request,'register.html')



def login_(request):
    if request.method =='POST':
        user_name = request.POST['username']
        password = request.POST['password']

        user = authenticate(request,username=user_name,password=password)
        print(user)
        
        if user is not None:
            login(request,user)
            return redirect('home')
        
        else:
            return render(request,'login.html',{'bool':True})
    return render(request,'login.html')

def logout_(request):
    logout(request)
    return render(request,'logout.html')

