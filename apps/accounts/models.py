from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin, User
from django.utils import timezone


    
class CustomUserManager(BaseUserManager):
    def create_user(self, mobile_number, name='', family='', active_code=None, email=None, password=None):
        if not mobile_number:
            raise ValueError('mobile is required')
        user = self.model(
            mobile_number=mobile_number,
            email=self.normalize_email(email),
            name=name,
            family=family,
            active_code=active_code,

        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, mobile_number, name, family, password=None, active_code=None, email=None):
        user = self.create_user(
            mobile_number=mobile_number,
            email=email,
            name=name,
            family=family,
            active_code=active_code,
            password=password
        )
        user.is_active = True
        user.is_admin = True
        user.is_superuser = True
        user.save(using=self._db)
        return user

    
class CustomUser(AbstractBaseUser, PermissionsMixin):
    mobile_number = models.CharField(
                    max_length=11, unique=True, )
    email = models.EmailField(max_length=200, blank=True, null=True,)
    name = models.CharField(max_length=50, blank=True,)
    family = models.CharField(max_length=50, blank=True, )
    address = models.TextField(null=True, blank=True)      
    register_date = models.DateField(default=timezone.now, )
    is_active = models.BooleanField(default='False',)    
    active_code = models.CharField(max_length=100, blank=True, null=True, )
    is_admin = models.BooleanField(default='False')

    USERNAME_FIELD = 'mobile_number'
    REQUIRED_FIELDS = ['name', 'family']

    objects = CustomUserManager()
    
    
# ===============================================    

    def __str__(self):
        return self.name+' '+self.family

    @property
    def is_staff(self):
        return self.is_admin


