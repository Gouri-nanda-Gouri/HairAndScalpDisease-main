from django.db import models

from Guest.models import *

# Create your models here.
class tbl_info(models.Model):
    info_title=models.CharField(max_length=50)
    info_desc=models.CharField(max_length=70)
    info_file=models.FileField(upload_to="Assets/Info/")
    info_status=models.IntegerField(default=0,null=True)
    admin_id=models.ForeignKey(tbl_admin,on_delete=models.CASCADE)