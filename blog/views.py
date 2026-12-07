from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.utils.text import slugify
# Create your views here.

from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect

from .models import Post, Category
from .forms import SignUpForm, PostForm, CommentForm


def post_list(request, category_slug=None):
    posts = Post.objects.filter(is_published=True).select_related(
        "author", "category"
    )

    category = None

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        posts = posts.filter(category=category)

    query = request.GET.get("q", "").strip()

    if query:
        posts = posts.filter(
            Q(title__icontains=query) | Q(body__icontains=query)
        )

    page_obj = Paginator(posts, 5).get_page(request.GET.get("page"))

    return render(request, "blog/post_list.html", {
        "page_obj": page_obj,
        "category": category,
        "query": query
    })


def post_detail(request, slug):
    post = get_object_or_404(
        Post.objects.select_related("author", "category"),
        slug=slug,
        is_published=True
    )

    comments = post.comments.filter(is_approved=True)

    if request.method == "POST":
        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.save()

            messages.success(request, "Your comment was added.")
            return redirect(post.get_absolute_url())

    else:
        form = CommentForm()

    return render(request, "blog/post_detail.html", {
        "post": post,
        "comments": comments,
        "form": form
    })


def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            messages.success(request, "Your account is ready.")

            return redirect("blog:post_list")

    else:
        form = SignUpForm()

    return render(request, "registration/signup.html", {
        "form": form
    })


@login_required
def post_create(request):
    form = PostForm(request.POST or None)

    if form.is_valid():
        post = form.save(commit=False)
        post.author = request.user

        if not post.slug:
            post.slug = slugify(post.title)

        post.save()
        return redirect(post.get_absolute_url())

    return render(request, "blog/post_form.html", {"form": form})


@login_required
def post_update(request, slug):
    post = get_object_or_404(Post, slug=slug, author=request.user)
    form = PostForm(request.POST or None, instance=post)

    if form.is_valid():
        form.save()
        return redirect(post.get_absolute_url())

    return render(request, "blog/post_form.html", {"form": form})


@login_required
def post_delete(request, slug):
    post = get_object_or_404(Post, slug=slug, author=request.user)

    if request.method == "POST":
        post.delete()
        return redirect("blog:post_list")

    return render(request, "blog/post_confirm_delete.html", {"post": post})