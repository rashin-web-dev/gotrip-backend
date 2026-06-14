import uuid
from django.db import models
from files import FileUpload
from apps.accounts.models import CustomUser
from django.utils import timezone
from apps.hotel.models import PeymentType

class foodContent(models.Model):
    name = models.CharField(max_length=100)  
    grams_weight = models.IntegerField()

    def __str__(self) -> str:
        return self.name

class foodType(models.Model):
    type_name = models.CharField(max_length=100)
    img_upload = FileUpload('images', 'food_type')  
    # food_img = models.ImageField(upload_to=img_upload.upload_to, null=True, blank=True)
    food_img =models.URLField()
    is_active = models.BooleanField(default='True')       
    description = models.TextField(null=True, blank=True)
    slug = models.SlugField(max_length=30, verbose_name='slug', unique=True)

    def __str__(self) -> str:
        return self.type_name

class Food(models.Model): 
    name = models.CharField(max_length=100)  
    type = models.ForeignKey(foodType, on_delete=models.SET_NULL, null=True, blank=True, related_name='foods_type') 
    description = models.TextField(null=True, blank=True)
    food_content = models.ManyToManyField(foodContent, blank=True) 
    price = models.PositiveBigIntegerField()
    img_upload = FileUpload('images', 'food')  
    # food_img = models.ImageField(upload_to=img_upload.upload_to, null=True, blank=True)
    food_img =models.URLField()
    is_active = models.BooleanField(default='True')       
    is_available = models.BooleanField(default='True',)       
    slug = models.SlugField(max_length=30, verbose_name='slug', unique=True)

    def __str__(self) -> str:
        
        return self.name



class FoodOrder(models.Model):
    Client = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='orders_client')
    food = models.ForeignKey(Food, on_delete=models.CASCADE, related_name="food_order")
    foods_number = models.PositiveSmallIntegerField(null=True,)
    order_date = models.DateTimeField(default=timezone.now)
    update_date = models.DateTimeField(auto_now=True)
    is_finally = models.BooleanField(default=False)
    order_code = models.UUIDField(unique=True, default=uuid.uuid4, editable=False)
    discount = models.IntegerField(blank=True, null=True, default=0)
    peyment_type = models.ForeignKey(PeymentType, on_delete=models.CASCADE, related_name="peyment_order", default=None, blank=True, null=True)

    

    
    def __str__(self):
        return self.Client.name 

# -------------------------------------------------------------------------------------

class FoodLike(models.Model):
    user_liked = models.ForeignKey(CustomUser,on_delete=models.CASCADE,null=True)
    food = models.ForeignKey(Food, on_delete=models.CASCADE)
    register_date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self) :
        return f'{self.user_liked} {self.food}' 