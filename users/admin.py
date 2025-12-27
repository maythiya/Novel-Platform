from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

# ให้หน้า Admin จัดการ User ที่มีนามปากกาได้
admin.site.register(User, UserAdmin)