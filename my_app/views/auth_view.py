from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout

def login_page(request):
    errors ={}
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        auth_user = User.objects.get(email=email)
        if auth_user:
            user = authenticate(request,username=auth_user.username,password=password) 
            if user is not None:
                login(request,user) #session generate garxa
                return redirect('index')
        else:
            errors['login_error'] = "Username does not exists"
            return render(request,'auth/login_page.html',{'errors':errors})
    return render(request,'auth/login_page.html')

def register_page(request):
    errors = {}
    if request.method=='POST':
        username= request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')
        
        if password != confirm_password:
            errors['confirm_password'] = "Password doesn't match."

        if not username:
            errors['username'] = "Username must be given."

        if not errors:
            user = User.objects.create(
                    username=username,
                    email=email
                )
            user.set_password(password)
            user.save()
            # user = User.objects.create_user(      #create_user la password encrypt garera store garxa
            #     username=username,
            #     email=email,
            #     password=password
            # )
            # user.save()       
            return redirect('login')
        else:
            errors['error'] = "Failed to Register"
            return render(request, 'auth/login_page.html', {'errors':errors})
    return render(request,'auth/register_page.html')

def logout_page(request):
    logout(request)
    return redirect('index')



#Expense_Income.objects.filter(type='income')