# core/admin.py
from django.contrib import admin
from .models import Member, Plan, Equipment, Enquiry

admin.site.register(Member)
admin.site.register(Plan)
admin.site.register(Equipment)
admin.site.register(Enquiry)
