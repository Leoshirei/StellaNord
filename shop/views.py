from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, "../templates/home_page.html")

def register_site(request):
    return render(request, "../templates/register_site.html")

def login_site(request):
    return render(request, "../templates/login_site.html")