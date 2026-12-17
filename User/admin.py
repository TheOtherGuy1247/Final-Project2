from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Branch, Member

class MemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'branch', 'BirthYear', 'created_at')
    prepopulated_fields = {'slug': ('name',)}

class BranchAdmin(admin.ModelAdmin):
    list_display = ('name',)
    prepopulated_fields = {'slug': ('name',)}

# Register your models here.
admin.site.register(User, UserAdmin)
admin.site.register(Branch, BranchAdmin)
admin.site.register(Member, MemberAdmin)
