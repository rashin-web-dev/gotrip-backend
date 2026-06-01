from django.urls import path
from . import views

app_name = 'BlogAPI'
urlpatterns = [
    path('article/',views.ArticleAPI.as_view(),name='article'),     
    path('advertising/',views.AdvertisingAPI.as_view(),name='advertising'),     


]