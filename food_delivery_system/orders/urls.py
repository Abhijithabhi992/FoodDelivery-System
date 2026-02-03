from django.urls import path
from . import views 

urlpatterns = [
    path('place-order/<int:restaurant_id>/', views.PlaceOrderView.as_view(), name='place_order'),
    path('track-order/<int:id>/', views.TrackOrderView.as_view(), name='track_order'),

    path('add-to-cart/<int:item_id>/', views.AddToCartView.as_view(), name='add_to_cart'),
    path('cart/', views.CartView.as_view(), name='cart'),
    path('remove-from-cart/<int:item_id>/', views.RemoveFromCartView.as_view(), name='remove_from_cart'),

    path('confirm-order/', views.ConfirmOrderView.as_view(), name='confirm_order'),
    path('payment/', views.PaymentView.as_view(), name='payment'),  # ✅ NO ID HERE

    path('update-location/<int:order_id>/', views.UpdateLocationView.as_view(), name='update_location'),
    path("order-success/<int:id>/",views.OrderSuccessView.as_view(),name="order_success"),
    path("payment-success/",views.payment_success,name="payment_success"
),

]
