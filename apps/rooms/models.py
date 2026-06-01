import uuid
from django.db import models
from files import FileUpload
from apps.accounts.models import CustomUser
from django.core.validators import MaxValueValidator, MinValueValidator
from apps.hotel.models import PeymentType
from django.utils import timezone




class roomStyles(models.Model):
    room_type = models.CharField(max_length=70)
    description = models.TextField(null=True, blank=True)
    def __str__(self):
        return f'{self.room_type}'


class Room(models.Model):
    room_name = models.CharField(max_length=50)
    description = models.TextField(null=True, blank=True)
    img_upload = FileUpload('images', 'room')  
    # main_img = models.ImageField(upload_to=img_upload.upload_to, null=True, blank=True)
    main_image =models.URLField()
    price = models.PositiveBigIntegerField()
    add_percentage = models.IntegerField(blank=True, default=0) 
    room_styles = models.ForeignKey(roomStyles, on_delete=models.SET_NULL, null=True)
    beds = models.PositiveIntegerField()
    main_capacity = models.PositiveIntegerField( blank=True, default=0)
    addition_capacity = models.PositiveIntegerField( blank=True, default=0)
    is_active = models.BooleanField(default='True')       
    slug = models.SlugField(max_length=30, verbose_name='slug', unique=True)
    is_available = models.BooleanField(default='True',)       
        
    def __str__(self):
        return f'{self.room_name}'


class roomGallery(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='room_gallery')
    room_upload = FileUpload('images', 'room')  
    # room_img = models.ImageField(upload_to=room_upload.upload_to, null=True, blank=True)
    room_img =models.URLField()
    is_active = models.BooleanField(default=False,)
    order = models.PositiveSmallIntegerField( help_text="Sort images for display", null=True, blank=True)
    
    def __str__(self) -> str:
        return f"{self.room_img}"

class roomRating(models.Model):
    user_liked = models.ForeignKey(CustomUser,on_delete=models.CASCADE,null=True)
    room = models.ForeignKey(Room,on_delete=models.CASCADE,null=True, related_name='likes_room')
    register_date = models.DateTimeField(auto_now_add=True)
    score = models.PositiveSmallIntegerField(validators=[MinValueValidator(0),MaxValueValidator(5)])
    def __str__(self) -> str:
        return f'{self.user_liked} {self.room}'



class RoomReservation(models.Model):
    reservatore = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    persons_number = models.PositiveSmallIntegerField(null=True,)
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="room_reserv")
    reserv_date = models.DateTimeField(default=timezone.now)
    update_date = models.DateTimeField(auto_now=True)
    is_finally = models.BooleanField(default=False)
    order_code = models.UUIDField(unique=True, default=uuid.uuid4, editable=False)
    discount = models.IntegerField(blank=True, null=True, default=0)
    peyment_type = models.ForeignKey(PeymentType, on_delete=models.CASCADE, related_name="peyment_reserv", default=None, blank=True, null=True)
    entry_date = models.DateField()
    exit_date = models.DateField()
    exit = models.BooleanField(default='False')       # user can True it  whene guest exit


    
    def __str__(self):
        return self.reservatore.name

# -------------------------------------------------------------------------------------

class RoomLike(models.Model):
    user_liked = models.ForeignKey(CustomUser,on_delete=models.CASCADE,null=True)
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='room_like') 
    register_date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self) :
        return f'{self.user_liked} {self.room}' 