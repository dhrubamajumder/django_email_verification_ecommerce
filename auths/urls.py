from django.urls import path
from . import views

urlpatterns = [
    path("", views.user_signup, name="signup"),
    path("login/", views.user_login, name="login"),
    path("verify/<str:token>/", views.verify_email, name="verify_email"),
    path('logout/', views.user_logout, name='logout'),
    path("home/", views.home, name="home"),
]   
