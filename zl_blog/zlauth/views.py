from django.shortcuts import render,redirect,reverse,HttpResponse,HttpResponseRedirect
from django.http.response import JsonResponse
import string
import random
from django.core.mail import send_mail
from .models import CaptchaModel
from django.views.decorators.http import require_http_methods
from .forms import RegisterForm,LoginForm
from django.contrib.auth import get_user_model,login,logout

User=get_user_model()

# Create your views here.

@require_http_methods(['POST','GET'])
def zllogin(request):
    if request.method=="GET":
        return render(request,'login.html')
    else:
        pass
        form=LoginForm(request.POST)
        if form.is_valid():
            email=form.cleaned_data.get('email')
            password=form.cleaned_data.get('password')
            remember=form.cleaned_data.get('remember')
            user=User.objects.filter(email=email).first()
            if user and user.check_password(password):
                login(request,user)
                if not remember:
                    request.session.set_expiry(0)
                return redirect('/')
            else:
                pass
                return redirect(reverse('login'))

def zllogout(request):
    logout(request)
    return HttpResponseRedirect('/auth/login')



@require_http_methods(['GET','POST'])
def register(request):
    if request.method=='GET':
        return render(request,'register.html')
    else:
        form=RegisterForm(request.POST)
        if form.is_valid():
            email=form.cleaned_data.get('email')
            username=form.cleaned_data.get('username')
            password=form.cleaned_data.get('password')
            # password2=form.cleaned_data.get('password2')
            # if password2!=password1:
            #     return HttpResponse('两次密码不一样')
            User.objects.create_user(email=email,username=username,password=password)
            return redirect(reverse('login'))
        else:
            print(form.errors)
            return redirect(reverse('register'))
def send_email_captcha(request):
    email=request.GET.get('email')
    if not email:
        return JsonResponse({'code':400,'message':'必须传递邮箱！'})
    captcha="".join(random.sample(string.digits,4))
    CaptchaModel.objects.update_or_create(email=email,defaults={'captcha':captcha})
    send_mail('知了博客注册验证码',f'您的注册验证码是:{captcha}',recipient_list=[email],from_email=None)
    return JsonResponse({'code':200,'message':'邮箱验证码验证成功'})