from django.shortcuts import render,redirect
from Admin_Login.models import user,medicine

# Create your views here.

def Login(request):

    if request.POST:
        username=request.POST['username']
        password=request.POST['password']

        try:
            usr=user.objects.get(username=username,password=password)
            return redirect(f'/user_home/{usr.id}/')
        except user.DoesNotExist:
            return render(request,'login.html',{'error':'Invalid username or password'})
        

    return render(request,'login.html')

def user_home(request,user_id):
    usr=user.objects.get(id=user_id)
    medicin=medicine.objects.filter(user=usr)
    return render(request,'user_home.html',{'user':usr,'medicine':medicin})