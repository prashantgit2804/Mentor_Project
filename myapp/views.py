from django.shortcuts import render,redirect
from .models import *
import random
from django.conf import settings
from django.core.mail import send_mail
from django.views.decorators.csrf import csrf_exempt

# Create your views here.

def index(request):
    course = Courses.objects.all()
    return render(request,'index.html',{'course':course})


def signup(request):

    if request.method=="POST":
        try:
            user = User.objects.get(email=request.POST['email'])
            msg = "User already exist!!"
            return render(request,'signup.html',{'msg':msg})
        
        except:
            if request.POST['password']==request.POST['cpassword']:
                User.objects.create(
                    name = request.POST['name'],
                    email = request.POST['email'],
                    mno = request.POST['mno'],
                    password = request.POST['password'],
                    profile = request.FILES['profile'],
                    usertype = request.POST['usertype']
                )
                msg = "Signup Successfully!!"
                return render(request,'signup.html',{'msg':msg})
            
            else:
                msg = "Password & confirm password does not match!!"
                return render(request,'signup.html',{'msg':msg})
    else:
        return render(request,'signup.html')
    
@csrf_exempt
def login(request):
    if request.method=="POST":
        

        try:
            user = User.objects.get(email=request.POST['email'])
            if user.password==request.POST['password']:
                request.session['email']=user.email
                request.session['profile']=user.profile.url
                if user.usertype=="customer":
                    return redirect('index')
                elif user.usertype=="manager":
                    return redirect('mindex')
            else:
                msg = "Password does not match!!"
                return render(request,'login.html',{'msg':msg}) 

        except:
            msg = "Email does not match!!"
            return render(request,'login.html',{'msg':msg})       
    else:
        return render(request,'login.html')
    

def logout(request):
    del request.session['email']
    del request.session['profile']
    return redirect('login')


def fpass(request):
    if request.method=="POST":
        try:
            user=User.objects.get(email=request.POST['email'])
            otp = random.randint(1001,9999)
            subject = 'OTP FOR forgot-password'
            message = 'Hi'+user.name+' your otp is : '+str(otp)
            email_from = settings.EMAIL_HOST_USER 
            recipient_list = [user.email,]
            send_mail(subject,message,email_from,recipient_list)

            request.session['email'] = user.email
            request.session['otp'] = otp
            print(otp)
            print(request.session['email'])
            return render(request,'otp.html')
        

        except:
            msg = "Email does not exist!!"    
            return render(request,'fpass.html',{'msg':msg})
        
    else:
        return render(request,'fpass.html')
        

def otp(request):
    if request.method=="POST":
        try:
            otp = int(request.session['otp'])
            uotp = int(request.POST['uotp'])

            if otp==uotp:
                del request.session['otp']
                return render(request,'newpass.html')
            
            else:
                msg = "Invalid OTP!!"
                return render(request,'otp.html',{'msg':msg})
        except:
            pass            
    else:
        return render(request,'otp.html')


def newpass(request):
    if request.method=="POST":
        try:
            user = User.objects.get(email=request.session['email'])
            print("***********",user)
            if request.POST['npassword']==request.POST['cnpassword']:
                user.password = request.POST['npassword']
                user.save()
                del request.session['email']
                return redirect('login')
            
            else:
                msg = "Password & confirm password does not match!!"
                return render(request,'newpass.html',{'msg':msg})
            
        except Exception as e:
            print("**************",e)
            return render(request,'newpass.html')
                
    else:
        return render(request,'newpass.html')
    
def cpass(request):
    user = User.objects.get(email=request.session['email'])
    if request.method=="POST":
        
        try:
            
            if user.password==request.POST['opassword']:
                if request.POST['npassword']==request.POST['cnpassword']:
                    user.password = request.POST['npassword']
                    user.save()
                    return redirect('logout')
                
                else:
                    msg = "New password & confirm new password does not match!!"
                    if user.usertype=="customer":
                        return render(request,'cpass.html',{'msg':msg})
                    elif user.usertype=="manager":
                        return render(request,'mcpass.html',{'msg':msg})
            else:
                msg = "Old password does not match!!"
                if user.usertype=="customer":
                    return render(request,'cpass.html',{'msg':msg})
                elif user.usertype=="manager":
                    return render(request,'mcpass.html',{'msg':msg})
            
                
        except:
            pass

    else:
        if user.usertype=="customer":
            return render(request,'cpass.html')

        elif user.usertype=="manager":
            return render(request,'mcpass.html')




def profile(request):
    user = User.objects.get(email=request.session['email'])

    if request.method=="POST":
        user.name = request.POST['name']
        user.mno = request.POST['mno']
        try:
            user.profile = request.FILES['profile']
            user.save()
            request.session['profile']=user.profile.url

        except:
            pass

        user.save()
        if user.usertype=="customer":
            return redirect('index')
        elif user.usertype=="manager":
            return redirect('mindex')
    else:
        if user.usertype=="customer":
            return render(request,'profile.html',{'user':user})
        elif user.usertype=="manager":
            return render(request,'mprofile.html',{'user':user})


def mindex(request):
    return render(request,'mindex.html')


def add(request):
    if request.method=="POST":
        try:
            user = User.objects.get(email=request.session['email'])

            Courses.objects.create(
                cname =  request.POST['cname'],
                cprice = request.POST['cprice'],
                desc = request.POST['desc'],
                duration = request.POST['duration'],
                tname = request.POST['tname'],
                texp  = request.POST['texp'],
                cimage = request.FILES['cimage']
            )
            msg = "Course Addedd successfully!!"
            return render(request,'add.html',{'msg':msg})
        
        except:
            pass

    else:
        return render(request,'add.html')
    

def view(request):
    user = User.objects.get(email=request.session['email'])
    course = Courses.objects.all()
    return render(request,'view.html',{'course':course})



def cdetails(request,pk):
    user = User.objects.get(email=request.session['email'])
    course = Courses.objects.get(pk=pk)
    return render(request,'cdetails.html',{'course':course})


def edit(request,pk):
    user = User.objects.get(email=request.session['email'])
    course = Courses.objects.get(pk=pk)
    
    if request.method=="POST":
        course.cname = request.POST['cname']
        course.cprice = request.POST['cprice']
        course.save()
        return redirect('view')
    else:
        return render(request,'edit.html',{'course':course})


def delete(request,pk):
    user = User.objects.get(email=request.session['email'])
    course = Courses.objects.get(pk=pk)
    course.delete()
    return redirect('view')


