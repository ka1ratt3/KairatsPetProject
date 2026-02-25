"""
URL configuration for blog project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from posts.views import (
    test_view,
    html_view,
    post_list_view,
    post_detail_view,
    post_create_view,
    post_edit_view,
    post_delete_view,
    home_view,
    signup_view,
    logout_view,
)
from django.conf.urls.static import static
from django.conf import settings


urlpatterns = [
    path("", home_view, name="home"),
    path("admin/", admin.site.urls),
    path("test/", test_view),
    path("html/", html_view),
    path("posts/", post_list_view, name="post_list"),
    path("posts/<int:post_id>/", post_detail_view, name="post_detail"),
    path("posts/create/", post_create_view, name="post_create"),
    path("posts/<int:post_id>/edit/", post_edit_view, name="post_edit"),
    path("posts/<int:post_id>/delete/", post_delete_view, name="post_delete"),
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="auth/login.html"),
        name="login",
    ),
    path("logout/", logout_view, name="logout"),
    path("signup/", signup_view, name="signup"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
