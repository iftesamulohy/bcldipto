from django.shortcuts import get_object_or_404, render

from .models import PressItem


def press_list(request):
    qs = PressItem.objects.all()
    ptype = request.GET.get("type", "")
    if ptype:
        qs = qs.filter(type=ptype)
    context = {
        "items": qs,
        "type_choices": PressItem.TYPE,
        "selected_type": ptype,
    }
    if request.htmx:
        return render(request, "press/partials/_press_grid.html", context)
    return render(request, "press/list.html", context)


def press_detail(request, slug):
    item = get_object_or_404(PressItem, slug=slug)
    return render(request, "press/detail.html", {"item": item})
