from django.urls import path
from . import views



app_name = 'FoodsAPI'
urlpatterns = [
    path('foods/',views.FoodsAPI.as_view(),name='Foods'),     
    path('food-like/',views.FoodLikeAPI.as_view(),name='food-like'),     
    path('delete-FoodLike/<int:id>/',views.DeleteFoodLike,name='delete-FoodLike'),     
    path('get-orders/',views.OrderAPI,name='order'),     
    path('food-types/',views.FoodTypesAPI.as_view(),name='Food-Types'),  
    path('order/<int:id>/', views.UpdateOrderAPI, name='update_order'),   
    path('delete-order/<int:id>/', views.DeleteOrder, name='delete_order'),    

]