from django.urls import path
from . import views
from apps.accounts.views import health

app_name='Accounts'
urlpatterns = [
    path('RegisterUser/',views.RegisterUserAPI.as_view(),name='RegisterUser'),
    path('UpdateUserAPI/<int:id>/',views.UpdateUserAPI,name='UpdateUserAPI'),
    path('health/',health,name='health'),
    path('LoginUserAPI/',views.LoginUserAPI.as_view(),name='LoginUserAPI'),
    path('LogoutUserAPI/',views.LogoutUserAPI.as_view(),name='LogoutUserAPI'),
    path('VerifyAPI/',views.VerifyAPI.as_view(),name='VerifyAPI'),
    path('UserCartAPI/<int:id>',views.UserCartAPI.as_view(),name='UserCartAPI'),
    path('RememberPasswordAPI/',views.RememberPasswordAPI.as_view(),name='RememberPasswordAPI'),
    path('change-password/<int:id>',views.ChangePasswordAPI,name='ChangePasswordAPI'),
    

]