from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.http import HttpResponse  # lo dejo por si necesito devolver algo simple mas adelante
from .models import Post, Category
from .forms import PostForm


def post_list(request):
    # traigo solo los posts publicados, los borradores no se muestran
    posts = Post.objects.filter(status="published")
    category_slug = request.GET.get("categoria")
    if category_slug:
        posts = posts.filter(category__name__iexact=category_slug)

    cant_posts = posts.count()  # esto lo use para debuggear que traiga bien los posts

    paginator = Paginator(posts, 6)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "page_obj": page_obj,
        "categories": Category.objects.all(),
    }
    return render(request, "blog/post_list.html", context)


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, status="published")
    return render(request, "blog/post_detail.html", {"post": post})


@login_required
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, "¡Post creado correctamente!")
            return redirect("blog:post_detail", slug=post.slug)
        else:
            # por las dudas aviso que algo esta mal, sino no se entiende por que no redirige
            messages.error(request, "Revisa los datos del formulario")
    else:
        form = PostForm()
    return render(request, "blog/post_form.html", {"form": form, "title": "Nuevo post"})


@login_required
def post_update(request, slug):
    post = get_object_or_404(Post, slug=slug, author=request.user)
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "Post actualizado correctamente.")
            return redirect("blog:post_detail", slug=post.slug)
    else:
        form = PostForm(instance=post)
    return render(request, "blog/post_form.html", {"form": form, "title": "Editar post"})


def about(request):
    # pagina estatica, no necesita mas logica por ahora
    return render(request, "blog/about.html")
