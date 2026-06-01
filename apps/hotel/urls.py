from . import views
from django.urls import path
app_name = 'HotelAPI'

urlpatterns = [
    path('',views.Index,name='Index'),
    path('gallery/',views.GalleryAPI.as_view(),name='Gallery'),
    path('contact-us/',views.ContactUsAPI.as_view(),name='ContactUsAPI'),

]
