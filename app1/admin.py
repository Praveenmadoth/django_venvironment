from django.contrib import admin

from app1.models import school

class school_admin(admin.ModelAdmin):
    list_display = ['school_rid','school_name','school_owner']

admin.site.register(school,school_admin)