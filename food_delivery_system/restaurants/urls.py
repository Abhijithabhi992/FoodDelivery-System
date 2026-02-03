from django.urls import path
from . import views 

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('restaurants/', views.RestaurantListView.as_view(), name='restaurant_list'),
    path('restaurants/add/', views.AddRestaurantView.as_view(), name='add_restaurant'),
    path('restaurants/edit/<int:id>/', views.EditRestaurantView.as_view(), name='edit_restaurant'),
    path('restaurants/delete/<int:id>/', views.DeleteRestaurantView.as_view(), name='delete_restaurant'),
    path('<int:restaurant_id>/menu/', views.MenuView.as_view(), name='menu'),
    path("menu/add/<int:restaurant_id>/", views.AddMenuItemView.as_view(), name="add_menu_item"),
    path("menu/edit/<int:id>/", views.EditMenuItemView.as_view(), name="edit_menu_item"),
    path("menu/delete/<int:id>/", views.DeleteMenuItemView.as_view(), name="delete_menu_item"),

]