import random

from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages

from users.models import UserProfile

from . utils import send_otp


class SignupView(View):
    def get(self, request):
        return render(request, "signup.html")

    def post(self, request):
        phone = request.POST.get("phone")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect("signup")

        if User.objects.filter(username=phone).exists():
            messages.error(request, "Phone number already registered")
            return redirect("signup")

        otp = random.randint(100000, 999999)


        request.session["signup_data"] = {
            "phone": phone,
            "email": email,
            "password": password1,
            "otp": str(otp)
        }


        send_otp(phone, otp)

        return redirect("verify_otp")


class VerifyOTPView(View):
    def get(self, request):
        return render(request, "verify_otp.html")

    def post(self, request):
        entered_otp = request.POST.get("otp")
        signup_data = request.session.get("signup_data")

        if not signup_data:
            messages.error(request, "Session expired. Please signup again.")
            return redirect("signup")

        if entered_otp != signup_data["otp"]:
            messages.error(request, "Invalid OTP")
            return redirect("verify_otp")


        user = User.objects.create_user(
            username=signup_data["phone"],
            email=signup_data["email"],
            password=signup_data["password"]
        )

        UserProfile.objects.create(
            user=user,
            phone=signup_data["phone"]
        )

 
        del request.session["signup_data"]

        messages.success(request, "Account verified successfully. Please login.")
        return redirect("login")


class LoginView(View):
    def get(self, request):
        return render(request, "login.html")

    def post(self, request):
        phone = request.POST.get("phone")
        password = request.POST.get("password")

        user = authenticate(request, username=phone, password=password)

        if user:
            login(request, user)
            return redirect("home")

        messages.error(request, "Invalid credentials")
        return render(request, "login.html")


class LogoutView(LoginRequiredMixin, View):
    def get(self, request):
        logout(request)
        return redirect("login")
