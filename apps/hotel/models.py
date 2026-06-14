
from django.db import models
from apps.accounts.models import CustomUser
from files import FileUpload



class Owner(models.Model):
    owner = models.ForeignKey(CustomUser, on_delete=models.CASCADE) 
    img_upload = FileUpload('images', 'owner')  
    # main_image = models.ImageField(upload_to=img_upload.upload_to, null=True, blank=True)
    main_image =models.URLField()
    is_active = models.BooleanField(default=True)       
    slug = models.SlugField(max_length=30, verbose_name='slug', unique=True)

    def __str__(self):
        return self.owner.name
# -------------------------------------------------------------------------------------

class Hotel(models.Model):
    owner = models.ForeignKey(Owner, on_delete=models.CASCADE) 
    name = models.CharField(max_length=100)  
    img_upload = FileUpload('images', 'hotel_banner')  
    # main_image = models.ImageField(upload_to=img_upload.upload_to, null=True, blank=True)
    main_image =models.URLField()
    is_active = models.BooleanField(default=True)       # list can be deactive
    slug = models.SlugField(max_length=30, verbose_name='slug', unique=True)
    
    
    def __str__(self):
        return self.name
# -------------------------------------------------------------------------------------

class Restaurant(models.Model): 
    name = models.CharField(max_length=100)  
    img_upload = FileUpload('images', 'restaurant_banner')  
    # main_image = models.ImageField(upload_to=img_upload.upload_to, null=True, blank=True)
    main_image =models.URLField()
    is_active = models.BooleanField(default=True)       
    slug = models.SlugField(max_length=30, verbose_name='slug', unique=True)
    
    
    def __str__(self):
        return self.name
# -------------------------------------------------------------------------------------
class Section(models.Model):
    name = models.CharField(max_length=100) 
    is_active = models.BooleanField(default=True)       
    slug = models.SlugField(max_length=30, verbose_name='slug') 

    def __str__(self):
        return self.name
# -------------------------------------------------------------------------------------

class Gallery(models.Model):
    section = models.ForeignKey(Section, on_delete=models.CASCADE) 
    img_upload = FileUpload('images', 'gallery')  
    # image = models.ImageField(upload_to=img_upload.upload_to, null=True, blank=True)
    image =models.URLField()
    is_active = models.BooleanField(default=True)       
    slug = models.SlugField(max_length=30, verbose_name='slug')

    def __str__(self):
        return self.slug
# -------------------------------------------------------------------------------------

class PeymentType(models.Model):
    peyment_title = models.CharField(max_length=50)  

    def __str__(self) -> str:
        return self.peyment_title
# -------------------------------------------------------------------------------------

class ContactUs(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    mobile_number = models.CharField(max_length=11 )
    is_user = models.BooleanField(default=False, editable=False)
    email = models.EmailField()
    subject = models.CharField(max_length=100)
    message = models.TextField()
    is_seen = models.BooleanField(default=False, null=True, blank=True,)
    register_date = models.DateTimeField(auto_now_add=True,)

    def check_user(self):
        try:
            CustomUser.objects.get(mobile_number=self.mobile_number)
            return True
        except:
            return False

    def save(self, *args, **kwargs):
        self.is_user = self.check_user()
        super(ContactUs, self).save(*args, **kwargs)
    
    def __str__(self):
        return f'{self.subject}'

    










