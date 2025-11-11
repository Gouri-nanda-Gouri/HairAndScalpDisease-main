from django.db import models

# Create your models here.
class tbl_admin(models.Model):
    admin_name=models.CharField(max_length=50)
    admin_email=models.CharField(max_length=50)
    admin_password=models.CharField(max_length=50)

class tbl_user(models.Model):
    user_name=models.CharField(max_length=50)
    user_email=models.CharField(max_length=50)
    user_contact=models.CharField(max_length=50)
    user_password=models.CharField(max_length=50)
    user_gender=models.CharField(max_length=50)
    user_photo=models.FileField(upload_to="Assets/User/")
    user_status=models.IntegerField(default=0)
    user_doj=models.DateField(auto_now_add=True)