from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.utils.timezone import now
from datetime import timedelta
import random
# from django_plotly_dash import DjangoDash

from dash import html, dcc
# from django_plotly_dash import DjangoDash
import plotly.express as px
from django.utils.translation import pgettext_lazy
from dash.dependencies import Input, Output

from config_soham.settings import SOCIALACCOUNT_LOGIN_ON_GET

from .models import OTP , show,profile_dash,Student,Skill,job_skills,job,Df_model
from django.contrib.auth.decorators import login_required
from allauth.socialaccount.models import SocialAccount
import pandas as pd



# specila fubction which only shows the templates or other things if person is loged in 


@login_required
def dashboard(request):
    google_user = SocialAccount.objects.all()
    # df = pd.read_csv('users.csv')
    # print("------------------------------------------>")
    # df['Quiz Score']=df['Quiz Score'].fillna(0)
    

    # print(df)
    # print("------------------------------------------>")



    
    # for _, row in df.iterrows():
    #     Df_model.objects.create(
    #         name=row['Name'],
    #         year=row['Year of Experience'],
    #         collage=row['Enter Collage'],
    #         skill=row['Aquired Skill'],
    #         score=row['Quiz Score'],
            
    #     )
    
    
    
   
    
    
    
    data=Df_model.objects.all()
    
    

    user = request.user
    context={
        'user':google_user,
        'data':data,
    }
    return render(request, 'home.html',context)


# if request.user.is_authenticated:
#     # show dashboard
# else:
#     return redirect('login')


def home(request):
    return render(request, 'skill_matcher/home.html')


def loginview(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(request, username=email, password=password)

        if user:
            # Generate OTP
            otp_value = str(random.randint(100000, 999999))

            # Save OTP
            OTP.objects.create(email=email, otp=otp_value)

            # Send Email
            send_mail(
                'Your OTP - DATAWORRIER',
                f'Your OTP is {otp_value}',
                'sohamzaware5@gmail.com',
                [email],
                fail_silently=False
            )

            # Store email in session (better than hidden input)
            request.session['email'] = email

            return render(request, 'skill_matcher/verify_otp.html')

        else:
            return render(request, 'login_333.html', {'error': 'Invalid credentials'})

    return render(request, '_333.html')


def verify_otp(request):
    if request.method == 'POST':
        otp_input = request.POST.get('otp')

        # Get email from session
        email = request.session.get('email')

        if not email:
            return render(request, 'login_333.html')

        otp_obj = OTP.objects.filter(email=email).last()

        # Check OTP + Expiry (5 minutes)
        if otp_obj and otp_obj.otp == otp_input:
            if now() - otp_obj.created_at < timedelta(minutes=5):

                user = User.objects.get(username=email)
                login(request, user)

                return render(request, 'skill_matcher/home.html')

        return render(request, 'skill_matcher/verify_otp.html', {'error': 'Invalid or expired OTP'})

    return render(request, 'skill_matcher/verify_otp.html')




def show_data(request):
    data = show.objects.all()
    if request.method=="POST":
        name = request.POST.get('name')
        no = request.POST.get('no')
        if no and no is int:
            
            context={
                'data':data,
                'no':no,
                'name':name,
                
            }
            show.objects.create(no=no,name=name)
            return render(request,'skill_matcher/show.html',context)
        context={
            'alert':'Please enter correct value'
        }
        # return render(request,'skill_matcher/show.html',context)

    context={
            'data':data,
            
    }
    
    return render(request,'skill_matcher/show.html',context)




def dash(request):
    
    
    soham_user = request.user
    
    job_match = job.objects.all()
    job_skill = job_skills.objects.all()
    job_search = job.objects.filter(name='Web Developer').values_list('id',flat=True)
    show_job = job_skills.objects.filter(name__in=job_search)
    
    
    student=Student.objects.all()
    skill=Skill.objects.all()
    soham=Student.objects.filter(name='Soham')
    soham_only_id = Student.objects.filter(name='Soham').values_list('id',flat=True) # shows only id column of students whose name is Soham
    show_skill_by_id = Skill.objects.get(id=1)
    val=show.objects.filter(name='Soham')
    val1=show.objects.filter(no=9284267841)
    data=show.objects.all()
    
    ids=[1,2]
    show_multiple_id=Skill.objects.filter(id__in=soham_only_id)
    
    # user=request.user
    user = User.objects.all()
    if request.method=="POST":
        name=request.POST.get('name')
        name_show = profile_dash.objects.contains(name)
        
        if name_show:
            return HttpResponse("name aleready exsists")
        no=request.POST.get('no')
        email=request.POST.get('email')
        collage=request.POST.get('collage')
        
        profile_dash.objects.create(name=name,no=no,email=email,collage=collage,)
        profile_show = profile_dash.objects.all()
        name_show = profile_dash.objects.filter(name='NEW')
        context={
            'val':val,
            'val1':val1,
            'data':data,
            'user':user,
            'profile':profile_show,
            'name':name_show,
            
            'student':student,
            'student':skill,
            'soham':soham,
        }
        return render(request,'skill_matcher/dash.html',context)
    
    
    context={
        'val':val,
        'val1':val1,
        'data':data,
        'user':user,
       
        'student':student,
        'skill':skill,
        'soham':soham,
        'soham_only_id':soham_only_id,
        'show_skill_by_id':show_skill_by_id,
        'show_multiple_id':show_multiple_id,
        'job_match':job_match,
        'job_skill':job_skill,
        'job_search':job_search,
        'show_job':show_job,
        'soham_user':soham_user,
        
        
        
    }
    return render(request,'skill_matcher/dash.html',context)

def add(request):
    def get_otp():
        return str(random.randint(100000,999999))
    if request.method=='POST':
      
       
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
       
        otp = get_otp()
       
        request.session['otp']=otp
        request.session['username']=username
        request.session['password']=password
        request.session['email']=email
        send_mail(
            subject='Welcome to our Django Project',
            message=f'Your OTP code is {otp}',
            from_email='sohamzaware5@gmail.com',
            recipient_list=[email],
            fail_silently=False,
        )
       
        
        return redirect('add_otp')
        
    context={
        'soham':'soham'
    }
    return render(request,'skill_matcher/add.html',context)


def add_otp(request):
    
    otp = request.session.get('otp')
    if not otp:
        return HttpResponse('Youe Session has been Expired')
    username = request.session.get('username','unknown')
    password = request.session.get('password','333333')
    email = request.session.get('email','unknown@gmail.com')
    
    context={
        'otp':otp,
        # 'username':username,
        # 'password':password,
        
    }
    
    if request.method=='POST':
        otp_check = request.POST.get('get_otp')
        if otp == otp_check:
            if User.objects.filter(username=username).exists():
                return HttpResponse('User aleready exsits')
            user=User.objects.create_user(
                username=username,
                email=email,
                password=password,
                
            )
            
            logout(request)
            login(request,user,backend='django.contrib.auth.backends.ModelBackend') # i add backend over to know that is it not google or any other authentication
            # request.session.flush()     do not use this this will delet all the data stored in the session  
            # request.session.pop('otp',None)
            # request.session.pop('username',None)
            # request.session.pop('email',None)
            # request.session.pop('password',None)
            for key in ['otp', 'username', 'email', 'password']:
                
                request.session.pop(key, None)
            if request.user.is_authenticated:
                return redirect('home')
                    
            return redirect('add')
        
    return render(request,'skill_matcher/add_otp.html',context)
        
        
        
    



