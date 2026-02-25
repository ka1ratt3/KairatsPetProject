from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import login, logout
from posts.models import Post

def test_view(request):
    return HttpResponse("hello world")

def html_view(request):
    return render(request, "base.html")

def post_list_view(request):
    posts = Post.objects.all()
    return render(request, "posts/post_list.html", context={"posts": posts})


def post_detail_view(request,post_id):
    post = Post.objects.get(id=post_id)
    return render(request, "posts/post_detail.html", context={'post':post})

def post_create_view(request):
    if request.method == "GET":
        return render(request, "posts/post_create.html")

    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")
        image = request.FILES.get("image")

        post = Post.objects.create(
            title=title,
            content=content,
            image=image,
        )

        return redirect(f"/posts/{post.id}/")


def home_view(request):
    posts = Post.objects.all()[:3]  # последние 3 поста, например
    return render(request, "home.html", {"posts": posts})


def signup_view(request):
    if request.method == "GET":
        return render(request, "auth/signup.html")

    if request.method == "POST":
        username = request.POST.get("username")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if password1 != password2:
            return render(
                request,
                "auth/signup.html",
                {"error": "Пароли не совпадают"},
            )

        if User.objects.filter(username=username).exists():
            return render(
                request,
                "auth/signup.html",
                {"error": "Пользователь с таким именем уже существует"},
            )

        user = User.objects.create_user(username=username, password=password1)
        login(request, user)
        return redirect("home")


def logout_view(request):
    logout(request)
    return redirect("home")


def post_edit_view(request, post_id):
    post = Post.objects.get(id=post_id)

    if request.method == "GET":
        return render(request, "posts/post_edit.html", {"post": post})

    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")
        image = request.FILES.get("image")

        post.title = title
        post.content = content
        if image:
            post.image = image
        post.save()

        return redirect("post_detail", post_id=post.id)


def post_delete_view(request, post_id):
    post = Post.objects.get(id=post_id)
    if request.method == "POST":
        post.delete()
        return redirect("post_list")

    return render(request, "posts/post_confirm_delete.html", {"post": post})
