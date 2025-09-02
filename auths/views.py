from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, get_user_model
from .models import Profile
from .utils import send_verification_email
from django.contrib import messages
from .models import Profile
User = get_user_model()
from django.shortcuts import get_object_or_404
from django.contrib.auth import logout
from accounts.models import Product



User = get_user_model()

def user_signup(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exist.")
            return redirect("signup")
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return redirect("signup")
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.is_active = True 
        user.save()
        profile = Profile.objects.create(user=user)
        send_verification_email(request, user, profile)
        messages.info(request, "Verification email sent. Please check your inbox.")
        return redirect("login")
    return render(request, "auth/signup.html")


def verify_email(request, token):
    profile = get_object_or_404(Profile, verification_token=token)

    if not profile.is_verified:
        profile.is_verified = True
        profile.verification_token = None  
        profile.save()
        messages.success(request, "Your email has been verified. Please login now.")
    else:
        messages.info(request, "Your email is already verified. Please login.")

    return redirect("login")


# -------------   Login Form   --------------------------
def user_login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        
        try:
            db_user = User.objects.get(email=email)
        except User.DoesNotExist:
            messages.error(request, "Invalid email or password!")
            return redirect("login")   
        user = authenticate(request, username=db_user.username, password=password)
        
        if user is not None:
            try:
                profile = Profile.objects.get(user=user)
            except Profile.DoesNotExist:
                messages.error(request, "Profile not found. Please contact support.")
                return redirect("login")
            
            if profile.is_verified:
                login(request, user)
                messages.success(request, "Logged in successfully!")
                print("hello 2")
                return redirect("home")
            else:
                messages.error(request, "Email not verified yet!")
                print("hello not 2")
                return redirect("login")
        else:
            messages.error(request, "Invalid credentials!")
            return redirect("login")

    return render(request, "auth/login.html")



# def home_view(request):
#     return render(request, 'shop/home.html')

def home(request):
    products = Product.objects.all()
    return render(request, "shop/home.html", {"products": products})

def user_logout(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect("login") 