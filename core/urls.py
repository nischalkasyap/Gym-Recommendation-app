from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page, name='home'),
    path('members/', views.manage_members, name='manage_members'),
]
