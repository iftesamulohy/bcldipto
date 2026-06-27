from django.shortcuts import get_object_or_404, render

from apps.projects.models import Project

from .models import (
    CompanyFact,
    CompanyValue,
    CorporateInfo,
    HeroSlide,
    Leader,
    Page,
    PhilosophyBlock,
    ProjectCategory,
)


def home(request):
    context = {
        "slides": HeroSlide.objects.filter(is_active=True),
        "philosophy": PhilosophyBlock.objects.all(),
        "categories": ProjectCategory.objects.filter(show_on_home=True),
        "featured": Project.objects.filter(
            is_active=True, is_featured=True
        ).select_related("location", "category")[:6],
    }
    return render(request, "pages/home.html", context)


def page_detail(request, slug):
    page = get_object_or_404(Page, slug=slug, is_active=True)
    return render(request, "pages/page.html", {"page": page})


def corporate(request):
    context = {
        "info": CorporateInfo.load(),
        "values": CompanyValue.objects.all(),
        "facts": CompanyFact.objects.all(),
        "leaders": Leader.objects.all(),
    }
    return render(request, "pages/corporate.html", context)
