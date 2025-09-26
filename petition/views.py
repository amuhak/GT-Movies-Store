from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Petition


# Create your views here.
def index(request):
    petition = Petition.objects.all()
    template_data = {"title": "Movies", "petition": petition}
    return render(request, "petition/index.html", {"template_data": template_data})


@login_required
def create_petition(request):
    if request.method == "POST" and request.POST["movieName"] != "":
        petition = Petition()
        petition.movieName = request.POST["movieName"]
        petition.user = request.user
        petition.save()
    return redirect("petition.index")


@login_required
def create_like(request, id):
    if request.method == "POST":
        petition = Petition.objects.get(id=id)
        petition.votes += 1
        petition.save()
    return redirect("petition.index")
