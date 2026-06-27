from django.shortcuts import render

from .models import CompanyStat, CoreBelief, Testimonial, TimelineEvent


def about(request):
    context = {
        "timeline": TimelineEvent.objects.all(),
        "beliefs": CoreBelief.objects.all(),
        "stats": CompanyStat.objects.all(),
        "testimonials": Testimonial.objects.all(),
    }
    return render(request, "about/about.html", context)
