from django.shortcuts import get_object_or_404, render

from .forms import JobApplicationForm
from .models import JobOpening


def career_list(request):
    jobs = JobOpening.objects.filter(is_open=True)
    return render(request, "careers/list.html", {"jobs": jobs})


def career_detail(request, slug):
    job = get_object_or_404(JobOpening, slug=slug)
    return render(
        request,
        "careers/detail.html",
        {"job": job, "form": JobApplicationForm()},
    )


def apply(request, slug):
    job = get_object_or_404(JobOpening, slug=slug, is_open=True)
    if request.method == "POST":
        form = JobApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.save()
            return render(
                request,
                "careers/partials/_apply_success.html",
                {"job": job},
            )
    else:
        form = JobApplicationForm()
    return render(
        request,
        "careers/partials/_apply_form.html",
        {"form": form, "job": job},
    )
