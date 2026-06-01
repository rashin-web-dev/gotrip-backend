from django.contrib import admin
from .models import Hotel, Owner, Restaurant, Gallery, Section, PeymentType, ContactUs
from admin_decorators import short_description
from django.db.models.aggregates import Count


@admin.register(Owner)
class OwnerAdmin(admin.ModelAdmin):
    list_display = ('owner', 'main_image', 'is_active', 'slug')
    list_editable = ['is_active', ]
    list_filter = ['is_active',]
    search_fields = [ 'owner', ]

# =====================================================


@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active')
    list_editable = ['is_active', ]
    list_filter = ['is_active',]
    search_fields = [ 'name', ]
    


# =====================================================
@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'main_image', 'is_active', 'slug')
    list_editable = ['is_active', ]
    list_filter = ['is_active',]
    search_fields = [ 'name', ]

# =====================================================
@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_active')
    list_editable = ['is_active', ]
    list_filter = ['is_active',]
    search_fields = [ 'name', ]

# =====================================================
@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ('section', 'image', 'slug', 'is_active')
    list_editable = ['is_active', ]
    list_filter = ['is_active',]
    search_fields = [ 'name', ]

# =====================================================
@admin.register(PeymentType)
class PeymentTypeAdmin(admin.ModelAdmin):
    list_display = ('peyment_title', )

# =====================================================
@admin.register(ContactUs)
class ContactUsAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'mobile_number', 'is_user', 
    'email', 'subject', 'message', 'is_seen', 'register_date')
    list_editable = ['is_seen', ]
    list_filter = ['is_seen', 'is_user']
    search_fields = [ 'mobile_number', 'first_name', 'last_name']
