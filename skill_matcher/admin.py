from django.contrib import admin
from .models import OTP, resume , show,profile_dash,Skill,Student,job,job_skills
from .models import Df_model

# Register your models here.


admin.site.register(resume)

admin.site.register(OTP)

admin.site.register(show)

admin.site.register(profile_dash)
admin.site.register(Skill)
admin.site.register(Student)
admin.site.register(job)
admin.site.register(job_skills)
admin.site.register(Df_model)

