from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    # path('login/',views.home,name='home'),
    path('verify',views.home,name='home'),
    path('show/',views.show_data,name='show'),
    path('dash/',views.dash,name='dash'),
    path('add/',views.add,name='add'),
    path('add_otp/',views.add_otp,name='add_otp'),
]
