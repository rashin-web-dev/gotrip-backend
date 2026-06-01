from django.urls import path, register_converter
from . import views


register_converter(views.DateConverter, 'date')

app_name = 'RoomsAPI'
urlpatterns = [
    path('rooms/',views.RoomsAPI.as_view(),name='Rooms'),     
    path('room-like/',views.RoomLikeAPI.as_view(),name='room-like'),     
    path('reservation/', views.ReservationAPI, name='reservation'),
    path('reservation/<int:id>/', views.UpdateReservationAPI, name='update_reservation'),   
    path('delete-reservation/<int:id>/', views.DeleteReservation, name='delete_reservation'),  
    path('delete-roomLike/<int:id>/', views.DeleteRoomLike, name='delete_roomLike'),  
    path('room/<int:room_id>/<date:mydate>',views.CheckRoom.as_view(),name='Room'),
]