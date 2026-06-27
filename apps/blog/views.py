from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from .models import Category, Post

PER_PAGE = 9


def post_list(request):
    qs = Post.objects.filter(is_published=True).select_related("category")
    cat = request.GET.get("cat", "")
    if cat:
        qs = qs.filter(category__slug=cat)
    page_obj = Paginator(qs, PER_PAGE).get_page(request.GET.get("page"))
    context = {
        "page_obj": page_obj,
        "categories": Category.objects.all(),
        "selected_cat": cat,
    }
    if request.htmx:
        return render(request, "blog/partials/_post_grid.html", context)
    return render(request, "blog/list.html", context)


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, is_published=True)
    related = (
        Post.objects.filter(is_published=True, category=post.category)
        .exclude(pk=post.pk)[:3]
    )
    return render(request, "blog/detail.html", {"post": post, "related": related})
