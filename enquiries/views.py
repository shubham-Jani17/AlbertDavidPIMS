from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import EnquiryForm

def index(request):
    form = EnquiryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your enquiry was sent.")
        return redirect("enquiries:index")
    return render(request, "enquiries/form.html", {"form": form})