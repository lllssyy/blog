from django.urls import path
from . import views
urlpatterns=[
    path('',views.index,name='index'),
    path('blog/<int:blog_id>',views.blog_detail,name='blog_detail'),
    path('blog/pub',views.pub_blog,name='pub'),
    path('blog/comment',views.blog_comment,name='comment'),
    path('blog/search',views.search,name='search'),
]