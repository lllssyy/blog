from django.shortcuts import render,HttpResponseRedirect,HttpResponse
from django.contrib.auth.decorators import login_required
from django.http.response import JsonResponse
from django.views.decorators.http import require_http_methods,require_POST
from .models import BlogCategory,Blog,BlogComment
from .forms import PubBlogForm
from django.db.models import Q

# Create your views here.

def index(request):
    blog=Blog.objects.all()
    return render(request,'index.html',locals())
def blog_detail(request,blog_id):
    try:
        blog=Blog.objects.get(pk=blog_id)
    except Exception as f:
        blog='什么也没有'
    return render(request,'blog_detail.html', {"blog":blog})

@login_required(login_url='/auth/login')
@require_http_methods(['GET','POST'])
def pub_blog(request):
    if request.method=='GET':
        category=BlogCategory.objects.all()
        return render(request,'pub_blog.html',context={'categorys':category})
    else:
        form=PubBlogForm(request.POST)
        if form.is_valid():
            title=form.cleaned_data.get('title')
            content=form.cleaned_data.get('content')
            category_id=form.cleaned_data.get('category')
            blog=Blog.objects.create(title=title,
                                content=content,
                                category_id=category_id,
                                auther=request.user)
            return JsonResponse({'code':200,'message':'博客发布成功','data':{'blog_id':blog.id}})
        else:
            print(form.errors)
            return JsonResponse({'code': 400, 'message': '参数错误'})

@require_POST
@login_required(login_url='/auth/login')
def blog_comment(request):
    blog_id=request.POST.get('blog_id')
    cm=request.POST.get('comment')
    if not cm:
        return HttpResponse('评论内容不可为空')
    BlogComment.objects.create(content=cm,blog_id=blog_id,auther=request.user)
    return HttpResponseRedirect('/blog/'+blog_id,{"blog_id":blog_id})

@require_http_methods(['GET'])
def search(request):
    key=request.GET.get('key')
    blog=Blog.objects.filter(Q(content__contains=key)|Q(title__contains=key))
    return render(request,'index.html',locals())