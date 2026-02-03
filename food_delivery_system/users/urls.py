from django.urls import path
from . import views
urlpatterns = [
    path('login-page/', views.LoginPageView.as_view(), name='login_page'),
    path('dashboard/', views.DashboardView.as_view(), name='dashboard'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('add-address/', views.AddAddressView.as_view(), name='add_address'),
    path('cart/', views.CartView.as_view(), name='cart'),
    path('change-password/', views.ChangePasswordView.as_view(), name='change_password'),
    path('profile/edit/', views.EditProfileView.as_view(), name='edit_profile'),
    path('address/edit/<int:address_id>/', views.EditAddressView.as_view(), name='edit_address'),
]

