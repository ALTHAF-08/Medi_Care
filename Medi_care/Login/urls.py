from django.urls import path,include
from . import views

urlpatterns = [
    path('login/',views.Login),
    path('user_home/<int:user_id>/',views.user_home,name='user_home')
    
]