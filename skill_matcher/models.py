from django.db import models
from django.contrib.auth import user_logged_in,update_session_auth_hash,aauthenticate,admin,alogin
from django.contrib.auth.models import User
# Create your models here.


class resume(models.Model):
    file = models.FileField(upload_to='resumes/')
    
    
class OTP(models.Model):
    email = models.EmailField()
    otp = models.CharField(max_length=4)
    created_at=models.DateTimeField(auto_now_add=False)


class show(models.Model):
    no = models.IntegerField(max_length=6,default=str(12334563))
    name = models.CharField(max_length=33, default="Unknown")
    
    def __str__(self):
        return  self.name
    
    
    
    
class profile_dash(models.Model):
    name=models.CharField(max_length=33,null=True)
    no=models.CharField(max_length=33,null=True)
    collage=models.CharField(max_length=33,null=True)
    email=models.CharField(max_length=33,null=True)
    
    
    
class try_otp(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    otp= models.CharField(max_length=6)
    creadted_at= models.DateField(auto_now_add=True)
    is_verified = models.BooleanField(default=False)
    
    def __str__(self):
        return self.user.email
    
    
    
    
class Skill(models.Model):
    name = models.CharField(max_length=50, unique=True)

class Student(models.Model):
    name = models.CharField(max_length=100)
    
    # passing_year = models.IntegerField()
    # college = models.CharField(max_length=100)
    # experience = models.IntegerField()
    # score = models.CharField(max_length=10, null=True, blank=True)
    # quiz_score = models.FloatField(null=True, blank=True)

    skills = models.ManyToManyField(Skill)
    
    
class job_skills(models.Model):
    name=models.CharField(unique=True)

class job(models.Model):
    name=models.CharField(max_length=53)
    skill = models.ManyToManyField(job_skills)
    
    
class Df_model(models.Model):
    name=models.CharField(null=True)
    year=models.IntegerField(null=True)
    collage=models.CharField(null=True)
    skill=models.CharField(null=True)
    score=models.CharField(null=True)
    
   
    

# class dash_data(models.Model):
#     name = models.CharField(null=True)
#     email = models.EmailField(null=True)
#     collage=models.CharField(null=True)
#     skills=models.Choices(null=True)
