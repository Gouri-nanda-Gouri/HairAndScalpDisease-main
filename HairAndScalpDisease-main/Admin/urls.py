from django.urls import path,include
from Admin import views
app_name="Admin"
urlpatterns = [
    path('Homepage/',views.Homepage,name='Homepage'),
    path('Info/',views.Info,name='Info'),
    path('disableInfo/<int:did>/',views.disableInfo,name='disableInfo'),
    path('enableInfo/<int:did>/',views.enableInfo,name='enableInfo'),
    path('deleteInfo/<int:did>/',views.deleteInfo,name='deleteInfo'),
]