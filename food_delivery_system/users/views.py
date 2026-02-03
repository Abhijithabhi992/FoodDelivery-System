from django.views import View
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import UserProfile, Address
from django.contrib import messages
from .models import UserProfile
from django.contrib.auth.models import User

class LoginPageView(View):
    def get(self, request):
        return render(request, 'login.html')

class DashboardView(LoginRequiredMixin, View):
    def get(self, request):
        if request.user.is_superuser or request.user.is_staff:
            return render(request, 'admin_dashboard.html')

        return render(request, 'user_dashboard.html')

class ProfileView(LoginRequiredMixin, View):
    def get(self, request):
        profile, created = UserProfile.objects.get_or_create(user=request.user)
        addresses = profile.addresses.all()
        return render(request, 'profile.html', {'addresses': addresses})

class AddAddressView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'add_address.html')

    def post(self, request):
        profile, _ = UserProfile.objects.get_or_create(user=request.user)

        Address.objects.create(
            profile=profile,
            house_name=request.POST.get('house_name'),
            street=request.POST.get('street'),
            city=request.POST.get('city'),
            pincode=request.POST.get('pincode')
        )
        return redirect('profile')
    
class CartView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'cart.html')
    
class ChangePasswordView(LoginRequiredMixin, View):

    def get(self, request):
        return render(request, "change_password.html")

    def post(self, request):
        current_password = request.POST.get("current_password")
        new_password = request.POST.get("new_password")

        user = request.user

        # Check current password
        if not user.check_password(current_password):
            messages.error(request, "Current password is incorrect")
            return redirect("change_password")

        # ✅ Correct way to update password
        user.set_password(new_password)
        user.save()

        messages.success(
            request,
            "Password updated successfully. Please login again."
        )
        return redirect("login")
    
class EditProfileView(LoginRequiredMixin, View):
    def get(self, request):
        profile, _ = UserProfile.objects.get_or_create(user=request.user)
        return render(request, 'edit_profile.html', {'profile': profile})

    def post(self, request):
        profile, _ = UserProfile.objects.get_or_create(user=request.user)

        new_username = request.POST.get('username')
        new_email = request.POST.get('email')
        new_phone = request.POST.get('phone')


        if User.objects.exclude(id=request.user.id).filter(username=new_username).exists():
            messages.error(request, "Username already taken")
            return redirect('edit_profile')


        request.user.username = new_username
        request.user.email = new_email
        request.user.save()

        profile.phone = new_phone
        profile.save()

        messages.success(request, "Profile updated successfully")
        return redirect('profile')

class EditAddressView(LoginRequiredMixin, View):
    def get(self, request, address_id):
        address = get_object_or_404(
            Address,
            id=address_id,
            profile__user=request.user
        )
        return render(request, 'edit_address.html', {'address': address})

    def post(self, request, address_id):
        address = get_object_or_404(
            Address,
            id=address_id,
            profile__user=request.user
        )

        address.house_name = request.POST.get('house_name')
        address.street = request.POST.get('street')
        address.city = request.POST.get('city')
        address.pincode = request.POST.get('pincode')
        address.save()

        messages.success(request, "Address updated successfully")
        return redirect('profile')
