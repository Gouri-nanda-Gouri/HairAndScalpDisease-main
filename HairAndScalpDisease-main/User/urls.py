from django.urls import path,include
from User import views
app_name="User"
urlpatterns = [
    path('HomePage/',views.HomePage,name="HomePage"),
    path('MyProfile/',views.MyProfile,name="MyProfile"),
    path('EditProfile/',views.EditProfile,name="EditProfile"),
    path('ChangePassword/',views.ChangePassword,name="ChangePassword"),
    path('Upload/',views.Upload,name="Upload"),
    path('History/',views.History,name="History"),
]