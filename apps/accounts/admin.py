from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser




class CustomUserAdmin(UserAdmin):

    list_display = (  'name', 'family','mobile_number', 'email', 'address', 'is_active', 'is_admin')
    list_filter = ('is_active', 'is_active', 'family')

    fieldsets = (
        (None, {"fields": ('mobile_number','password')}),
        ('Personal info', {"fields": ('email', 'name', 'family', 'address', 'active_code')}),
        ('Permissions', {"fields": ( 'groups', 'user_permissions', 'is_superuser', 'is_active')})
    )
    add_fieldsets = (
        (None, {"fields": ('email', 'mobile_number',  'name', 'family', 'address', 'password1', 'password2')}),        
    )
    search_fields = ('mobile_number','name', 'family', 'address')
    ordering = ('family',)
    filter_horizontal = ('groups', 'user_permissions')
    list_editable = ('is_active',)
                
    
        

                    
    class Media:
        css = {
            'all': ('css/admin_style.css',)
        }
        js = (
            'https://ajax.googleapis.com/ajax/libs/jquery/3.6.0/jquery.min.js', # jquery
            'js/admin_script.js',       
        )

admin.site.register(CustomUser, CustomUserAdmin)
# =====================================================================================================

