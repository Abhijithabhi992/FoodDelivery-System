from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from .models import Restaurant, MenuItem


# 🔐 ADMIN CHECK
class AdminRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff


# 🏠 HOME
class HomeView(TemplateView):
    template_name = "home.html"


# 🍽 RESTAURANT LIST
class RestaurantListView(View):
    def get(self, request):
        restaurants = Restaurant.objects.all()
        return render(request, "restaurant_list.html", {
            "restaurants": restaurants
        })


# ➕ ADD RESTAURANT (ADMIN)
class AddRestaurantView(LoginRequiredMixin, AdminRequiredMixin, View):

    def get(self, request):
        return render(request, "restaurant_form.html")

    def post(self, request):
        Restaurant.objects.create(
            name=request.POST.get("name"),
            address=request.POST.get("address"),
            rating=request.POST.get("rating", 5),
            image=request.FILES.get("image")
        )
        return redirect("restaurant_list")


# ✏️ EDIT RESTAURANT (ADMIN)
class EditRestaurantView(LoginRequiredMixin, AdminRequiredMixin, View):

    def get(self, request, id):
        restaurant = get_object_or_404(Restaurant, id=id)
        return render(request, "restaurant_form.html", {
            "restaurant": restaurant
        })

    def post(self, request, id):
        restaurant = get_object_or_404(Restaurant, id=id)

        restaurant.name = request.POST.get("name")
        restaurant.address = request.POST.get("address")
        restaurant.rating = request.POST.get("rating", restaurant.rating)

        if request.FILES.get("image"):
            restaurant.image = request.FILES.get("image")

        restaurant.save()
        return redirect("restaurant_list")


# 🗑 DELETE RESTAURANT (ADMIN – SAFE)
class DeleteRestaurantView(LoginRequiredMixin, AdminRequiredMixin, View):

    def post(self, request, id):
        restaurant = get_object_or_404(Restaurant, id=id)
        restaurant.delete()
        return redirect("restaurant_list")


# 📋 MENU VIEW
class MenuView(View):
    def get(self, request, restaurant_id):
        restaurant = get_object_or_404(Restaurant, id=restaurant_id)
        menu_items = MenuItem.objects.filter(
            restaurant=restaurant,
            is_available=True
        )

        return render(request, "menu.html", {
            "restaurant": restaurant,
            "menu_items": menu_items
        })

# ➕ ADD MENU ITEM (ADMIN)
class AddMenuItemView(LoginRequiredMixin, AdminRequiredMixin, View):
    def get(self, request, restaurant_id):
        restaurant = get_object_or_404(Restaurant, id=restaurant_id)
        return render(request, "menu_form.html", {"restaurant": restaurant})

    def post(self, request, restaurant_id):
        restaurant = get_object_or_404(Restaurant, id=restaurant_id)

        MenuItem.objects.create(
            restaurant=restaurant,
            name=request.POST.get("name"),
            description=request.POST.get("description"),
            price=request.POST.get("price"),
            image=request.FILES.get("image"),
            is_available=True
        )

        return redirect("menu", restaurant_id=restaurant.id)


# ✏️ EDIT MENU ITEM (ADMIN)
class EditMenuItemView(LoginRequiredMixin, AdminRequiredMixin, View):
    def get(self, request, id):
        item = get_object_or_404(MenuItem, id=id)
        return render(request, "menu_form.html", {"item": item})

    def post(self, request, id):
        item = get_object_or_404(MenuItem, id=id)

        item.name = request.POST.get("name")
        item.description = request.POST.get("description")
        item.price = request.POST.get("price")

        if request.FILES.get("image"):
            item.image = request.FILES.get("image")

        item.save()
        return redirect("menu", restaurant_id=item.restaurant.id)


# 🗑 DELETE MENU ITEM (ADMIN)
class DeleteMenuItemView(LoginRequiredMixin, AdminRequiredMixin, View):
    def post(self, request, id):
        item = get_object_or_404(MenuItem, id=id)
        restaurant_id = item.restaurant.id
        item.delete()
        return redirect("menu", restaurant_id=restaurant_id)
