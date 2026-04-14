from django.urls import path
from django.views.generic import TemplateView
from . import views

urlpatterns = [
    # path('dash/', TemplateView.as_view(template_name='dashboard/dash.html')),
    path('dash/',views.dash,name='dash'),
    
] 