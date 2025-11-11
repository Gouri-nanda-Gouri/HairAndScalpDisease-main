from django.shortcuts import render

from Admin.models import *
from User.models import *

# Create your views here.
def Homepage(request):
        return render(request,'Admin/Homepage.html')
def Info(request):
        aid=request.session.get('aid')
        admin=tbl_admin.objects.get(id=aid)
        infoData = tbl_info.objects.filter(admin_id=admin)
        
        if request.method=="POST":
                title=request.POST['txt_title']
                description=request.POST['txt_desc']
                file=request.FILES.get('file_info')
                tbl_info.objects.create(info_title=title,info_desc=description,admin_id=admin,info_file=file)
                return render(request,'Admin/Info.html',{'msg':'Info Added Successfully','infoData':infoData})
        else:
                return render(request,'Admin/Info.html',{'infoData':infoData})
def disableInfo(request,did):
        info=tbl_info.objects.get(id=did)
        info.info_status=1
        info.save()
        return render(request,'Admin/Info.html',{'msg':'Info Disabled '})
def enableInfo(request,did):
        info=tbl_info.objects.get(id=did)
        info.info_status=0
        info.save()
        return render(request,'Admin/Info.html',{'msg':'Info Enabled '})

def deleteInfo(request,did):
        info=tbl_info.objects.get(id=did)
        info.delete()
        return render(request,'Admin/Info.html',{'msg':'Info Deleted'})


   