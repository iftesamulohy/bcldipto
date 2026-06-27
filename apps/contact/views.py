from django.shortcuts import render

from .forms import ContactForm, FeedbackForm


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "contact/partials/_contact_success.html")
        if request.htmx:
            return render(
                request, "contact/partials/_contact_form.html", {"form": form}
            )
    else:
        form = ContactForm()
    return render(request, "contact/contact.html", {"form": form})


def feedback(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "partials/_feedback_success.html")
        return render(request, "partials/_feedback_form.html", {"form": form})
    # GET — return a fresh form (used to (re)populate the modal)
    form = FeedbackForm(initial={"page_url": request.GET.get("page_url", "")})
    return render(request, "partials/_feedback_form.html", {"form": form})
