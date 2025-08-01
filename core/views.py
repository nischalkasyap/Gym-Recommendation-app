from django.shortcuts import render
from .models import Member  # make sure Member model exists

def home_page(request):
    return render(request, 'home.html')

def manage_members(request):
    members = Member.objects.all()
    return render(request, 'manage_members.html', {'members': members})
