from django.db import models

from Guest.models import *

# Create your models here.
class tbl_upload(models.Model):
    upload_title = models.CharField(max_length=50)
    upload_desc= models.CharField(max_length=70)
    upload_file = models.FileField(upload_to="Assets/Uploads/")
    upload_date = models.DateTimeField(auto_now_add=True)
    upload_result = models.CharField(max_length=80)
    user=models.ForeignKey(tbl_user, on_delete=models.CASCADE)