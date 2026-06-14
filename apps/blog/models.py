from django.db import models
from files import FileUpload
from django.utils import timezone


class articleGroup(models.Model):
    group_title = models.CharField(max_length=100)

    def __str__(self) -> str:
        return self.group_title

class Article(models.Model):
    group_title = models.ForeignKey(articleGroup, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    img_upload = FileUpload('images', 'article')  
    # main_image = models.ImageField(upload_to=img_upload.upload_to, null=True, blank=True)
    main_image =models.URLField()
    text = models.TextField()
    key_words = models.CharField(max_length=200)
    register_date = models.DateTimeField(auto_now_add=True)
    publish_date = models.DateTimeField(default=timezone.now)
    update_date = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default='True')       
    slug = models.SlugField(max_length=30, verbose_name='slug', unique=True)

    def __str__(self) -> str:
        return self.title
# -----------------------------------------------------------------------------------------------------
    
class Advertising(models.Model):
    title = models.CharField(max_length=100)
    img_upload = FileUpload('images', 'advertising')  
    # main_image = models.ImageField(upload_to=img_upload.upload_to, null=True, blank=True)
    main_image =models.URLField()
    link = models.URLField()
    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
