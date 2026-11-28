from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name = "home"),
    path('register/', views.register_site, name = "register"),
    path('login/', views.login_site, name = "login")
]
