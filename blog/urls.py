
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = "blog"

urlpatterns = [
    path("", views.post_list, name="post_list"),

    path("category/<slug:category_slug>/", views.post_list, name="category_posts"),

    # Create post — keep this ABOVE the post detail URL
    path("post/new/", views.post_create, name="post_create"),

    # Post detail, edit and delete
    path("post/<slug:slug>/", views.post_detail, name="post_detail"),
    path("post/<slug:slug>/edit/", views.post_update, name="post_update"),
    path("post/<slug:slug>/delete/", views.post_delete, name="post_delete"),

    # User authentication
    path("signup/", views.signup, name="signup"),
    path("login/", auth_views.LoginView.as_view(
        template_name="registration/login.html"
    ), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]
