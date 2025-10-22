from django.shortcuts import render,redirect
from .models import doctor,user,medicine
from django.contrib.auth import login,logout,authenticate

# Create your views here.

def Admin_Login(request):
    error=None
    if request.POST:
        username=request.POST['username']
        password=request.POST['password']
        
        try:
            user=doctor.objects.get(username=username,password=password)
            
            return redirect('admin_view')
        except user.DoesNotExist:
            return render(request,'ad_login.html',{'error':'invalid'})
        

            


    return render(request,'ad_login.html')

def admin_view(request):
    if request.POST:
        username=request.POST['username']
        password=request.POST['password']
        blood=request.POST['blood']
        gender=request.POST['gender']
        age=request.POST['age']
        
        new_user=user.objects.create(
            username=username,
            password=password,
            blood=blood,
            gender=gender,
            age=age
        )
        return redirect('add_medicine',user_id=new_user.id)

    return render(request,'admin_view.html')

def add_medicine(request,user_id):
    user_instance=user.objects.get(id=user_id)

    if request.POST:
        sino=request.POST['sino']
        medicin=request.POST['medname']
        food=request.POST['food']

        medicine.objects.create(
            sino=sino,
            medicine_name=medicin,
            food_time=food,
            user=user_instance
        )
        return redirect('add_medicine',user_id=user_instance.id)
    
    return render(request,'admin_medicine.html')


