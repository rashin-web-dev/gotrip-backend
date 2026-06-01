from django.contrib import admin
from .models import Room, roomStyles, roomRating, RoomReservation, roomGallery, RoomLike



@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('room_name', 'price', 'add_percentage', 'room_styles', 'beds', 'main_capacity', 'addition_capacity', 'is_available', 'description')
    list_filter = ['is_available', 'beds', 'room_styles']
    search_fields = [ 'room_name',]
    list_editable =['is_available',]
    
@admin.register(roomGallery)
class roomGalleryAdmin(admin.ModelAdmin):
    list_display = ('room', 'room_img', 'is_active', 'order', )
    list_filter = ['is_active']
    search_fields = [ 'room',]
    list_editable =['is_active',]   
    
    
@admin.register(roomStyles)
class roomStylesAdmin(admin.ModelAdmin):
    list_display = ('room_type', 'description')

@admin.register(roomRating)
class roomRatingAdmin(admin.ModelAdmin):
    list_display = ('user_liked', 'room', 'score', 'register_date')

@admin.register(RoomLike)
class roomLikeAdmin(admin.ModelAdmin):
    list_display = ('user_liked', 'room', 'register_date')


@admin.register(RoomReservation)
class RoomReservationAdmin(admin.ModelAdmin):
    list_display = ('reservatore', 'persons_number', 'room', 'entry_date', 'exit_date', 'exit', 'reserv_date', 'update_date', 'is_finally', 'order_code', 'discount', 'peyment_type' )
    list_editable = ['exit', ]
    search_fields = [ 'room', ]



