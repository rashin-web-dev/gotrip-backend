from django.contrib import admin
from .models import foodContent, foodType, Food, FoodOrder, FoodLike



@admin.register(foodContent)
class foodContentAdmin(admin.ModelAdmin):
    list_display = ('name', 'grams_weight')

@admin.register(FoodLike)
class FoodLikeAdmin(admin.ModelAdmin):
    list_display = ('user_liked', 'food', 'register_date')


@admin.register(foodType)
class foodTypeAdmin(admin.ModelAdmin):
    list_display = ('type_name', 'description', 'is_active', 'slug')
    list_editable = ('is_active',)


@admin.register(Food)
class FoodAdmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'description', 
    'price', 'food_img', 'is_active', 'is_available', 'slug')
    list_filter = ['type', 'is_active']
    search_fields = [ 'name',]
    list_editable =['is_available', 'is_active']

@admin.register(FoodOrder)
class FoodOrderAdmin(admin.ModelAdmin):
    list_display = ('Client', 'food', 'foods_number', 'order_date', 'update_date', 'is_finally', 'order_code', 'discount', 'peyment_type'  )
    search_fields = [ 'Client', ]

