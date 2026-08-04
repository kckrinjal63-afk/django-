from django.shortcuts import render
from django.http import HttpResponse
from .models import Post


def index(request):
    posts = Post.objects.all()
    return render(request, 'blog/home.html', {'posts': posts})


def post_detail(request, slug):
    #post = Post.objects.get(slug=slug)
    post = Post.objects.filter(slug=slug).first()
    return render(request, 'blog/post_detail.html', {'post':post})


def about(request):
    return HttpResponse("<h1>This is the about page</h1>")
