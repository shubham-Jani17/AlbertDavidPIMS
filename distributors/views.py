from django.shortcuts import render

def index(request):
    return render(request, "placeholder.html", {"title": "Distributors"})