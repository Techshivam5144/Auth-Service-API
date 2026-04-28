from django.db import models
from django.contrib.auth.models import AbstractBaseUser,PermissionsMixin,BaseUserManager
# Create your models here.

class UserManager(BaseUserManager):
    def create_user(self,email,password,**extrafields):
        user = self.model()
        user.email = email
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self,email,password,**extrafields):
        user = self.model()
        user.email = email
        user.set_password(password)
        user.is_staff = True
        user.is_superuser = True
        user.save()
        return user

class User(AbstractBaseUser,PermissionsMixin):
    email = models.EmailField(unique=True)
    fullname = models.CharField(max_length=60)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    createdat = models.DateTimeField(auto_now_add=True)
    USERNAME_FIELD = 'email'
    objects = UserManager() #objects = manger = UserManager() also works 


class PasswordResetToken(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    token = models.CharField(max_length=200,unique=True)
    createdat = models.DateTimeField(auto_now_add=True)
    isused = models.BooleanField(default=False)