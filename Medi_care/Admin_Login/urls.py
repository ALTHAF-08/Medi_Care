from django.urls import path
from . import views


urlpatterns = [

    path('admin_login/',views.Admin_Login,name='login'),
    path('admin_view/',views.admin_view,name='admin_view'),
    path('add_medicine/<int:user_id>/',views.add_medicine,name='add_medicine')
    
]