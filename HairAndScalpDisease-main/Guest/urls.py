from django.urls import path,include
from Guest import views
app_name="Guest"
urlpatterns = [
    path('AdminRegister/',views.AdminRegister,name="AdminRegister"),
    path('UserRegistration/',views.UserRegistration,name="UserRegistration"),
    path('login',views.Login,name="Login"),
    path('',views.Index,name="Index"),
]