from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from apps.pages.models import ProjectCategory

from .forms import EnquiryForm
from .models import Location, Project

PER_PAGE = 8


def project_list(request):
    qs = (
        Project.objects.filter(is_active=True)
        .select_related("location", "category")
    )
    category = request.GET.get("category", "")
    ptype = request.GET.get("type", "")
    location = request.GET.get("location", "")

    if category:
        qs = qs.filter(category__slug=category)
    if ptype:
        qs = qs.filter(project_type=ptype)
    if location:
        qs = qs.filter(location__slug=location)

    page_obj = Paginator(qs, PER_PAGE).get_page(request.GET.get("page"))

    # Preserve active filters in the load-more URL
    params = {"category": category, "type": ptype, "location": location}
    querystring = "&".join(f"{k}={v}" for k, v in params.items() if v)

    context = {
        "page_obj": page_obj,
        "querystring": querystring,
        "categories": ProjectCategory.objects.all(),
        "locations": Location.objects.all(),
        "type_choices": Project.TYPE,
        "selected": {"category": category, "type": ptype, "location": location},
    }

    if request.htmx:
        # Same partial serves both filter-change (innerHTML) and load-more
        # (beforeend): cards render inline, the Load More button is updated
        # out-of-band so it advances to the next page or disappears.
        return render(request, "projects/partials/_project_grid.html", context)
    return render(request, "projects/list.html", context)


def project_detail(request, slug):
    project = get_object_or_404(
        Project.objects.select_related("location", "category"),
        slug=slug,
        is_active=True,
    )
    context = {
        "project": project,
        "specs": project.specs.all(),
        "gallery": project.gallery.all(),
        "amenities": project.amenities.select_related("amenity"),
        "form": EnquiryForm(),
        "related": Project.objects.filter(
            is_active=True, category=project.category
        ).exclude(pk=project.pk)[:3],
    }
    return render(request, "projects/detail.html", context)


def enquiry_create(request, slug):
    project = get_object_or_404(Project, slug=slug, is_active=True)
    if request.method == "POST":
        form = EnquiryForm(request.POST)
        if form.is_valid():
            enquiry = form.save(commit=False)
            enquiry.project = project
            enquiry.save()
            return render(
                request,
                "projects/partials/_enquiry_success.html",
                {"enquiry": enquiry},
            )
    else:
        form = EnquiryForm()
    return render(
        request,
        "projects/partials/_enquiry_form.html",
        {"form": form, "project": project},
    )
