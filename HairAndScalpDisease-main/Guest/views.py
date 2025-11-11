from django.shortcuts import render,redirect
from Guest.models import *

def AdminRegister(request):
    adminData=tbl_admin.objects.all()
    if request.method == "POST":
        name= request.POST.get("txt_name")
        email= request.POST.get("txt_email")
        password= request.POST.get("txt_password")
        tbl_admin.objects.create(admin_name=name,admin_email=email,admin_password=password)
        return render(request,'Guest/AdminRegister.html',{'msg':"Admin Data Inserted"})
    else:
         return render(request,"Guest/AdminRegister.html",{'adminData':adminData})

def UserRegistration(request):
    userData=tbl_user.objects.all()
    if request.method == "POST":
          name=request.POST.get("txt_name")
          email=request.POST.get("txt_email")
          password=request.POST.get("txt_password")
          gender=request.POST.get("gender")
          contact=request.POST.get("txt_contact")
          photo=request.FILES.get("file_photo")
          tbl_user.objects.create(user_name=name,user_email=email,user_password=password,user_gender=gender,user_contact=contact,user_photo=photo)
          return render(request,"Guest/UserRegistration.html",{'msg':"Registration Successfull"})
    else:
          return render(request,"Guest/UserRegistration.html",{'userData':userData})
def Login(request):
    if request.method == "POST":
         email=request.POST.get("txt_email")
         password=request.POST.get("txt_password")
         adminCount=tbl_admin.objects.filter(admin_email=email,admin_password=password).count()
         userCount=tbl_user.objects.filter(user_email=email,user_password=password).count()
         
         if adminCount>0:
             adminData=tbl_admin.objects.get(admin_email=email,admin_password=password)
             request.session['aid']=adminData.id
             return redirect('Admin:Homepage')
         elif userCount>0:
              userData=tbl_user.objects.get(user_email=email,user_password=password)
              request.session['uid']=userData.id
              return redirect('User:HomePage')
        
         else:
          return render(request,"Guest/Login.html",{'msg':"Invalid Login"})
    else:
       return render(request,"Guest/Login.html") 



def Index(request):
    return render(request,"Guest/Index.html")