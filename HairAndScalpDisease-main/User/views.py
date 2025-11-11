from django.shortcuts import render

from Guest.models import *
from User.models import *

# Create your views here.
def HomePage(request):  
    Userdata = tbl_user.objects.get(id=request.session['uid'])
    return render(request,"User/HomePage.html")
def MyProfile(request):
    Userdata = tbl_user.objects.get(id=request.session['uid'])
    return render(request,"User/MyProfile.html",{'Userdata':Userdata})
def EditProfile(request):
    editData=tbl_user.objects.get(id=request.session['uid'])
    if request.method == "POST":
        name=request.POST.get("txt_name")
        email=request.POST.get("txt_email")
        contact=request.POST.get("txt_contact")
        editData.user_name=name
        editData.user_email=email
        editData.user_contact=contact
        editData.save()
        return render(request,"User/EditProfile.html",{'msg':'Details Edited'})
    else:
        return render(request,"User/EditProfile.html",{'editData':editData})

def ChangePassword(request):
     editData=tbl_user.objects.get(id=request.session['uid'])
     if request.method == "POST":
         oldpassword=request.POST.get("txt_oldpass")
         newpassword=request.POST.get("txt_newpass")
         retypepassword=request.POST.get("txt_retypepass")
         if request.method == "POST":
            oldpassword=request.POST.get("txt_oldpass")
            newpassword=request.POST.get("txt_newpass")
            retypepassword=request.POST.get("txt_retypepass")
            UserPassword=editData.user_password
            if UserPassword == oldpassword:
                if newpassword == retypepassword:
                    editData.user_password=retypepassword
                    editData.save()
                    return render(request,"User/ChangePassword.html",{'msg':'Password Updated'})
                else:
                    return render(request,"User/ChangePassword.html",{'msg':' Password Mismatched'})
            else:
                        return render(request,"User/ChangePassword.html",{'msg':' Enter Correct Password '})

     else:
        return render(request, "User/ChangePassword.html")

def Upload(request):
    uid=request.session.get('uid')
    user=tbl_user.objects.get(id=uid)
    uploadData = tbl_upload.objects.filter(user=user)
    if request.method=="POST":
        title=request.POST['txt_title']
        description=request.POST['txt_desc']
        file=request.FILES.get('file_info')
        tbl_upload.objects.create(upload_title=title,upload_desc=description,user=user,upload_file=file)
        return render(request,"User/Upload.html",{'msg':' Uploaded Successfully','uploadData':uploadData})
    return render(request,"User/Upload.html",{'uploadData':uploadData})

def History(request):
    uid=request.session.get('uid')
    user=tbl_user.objects.get(id=uid)
    historyData=tbl_upload.objects.filter(user=user)
    return render(request,"User/History.html",{'historyData':historyData})

