from django.shortcuts import redirect, get_object_or_404
from django.views import View
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.urls import path
from decimal import Decimal
from .models import Order
from restaurants.models import Restaurant, MenuItem

import razorpay
import json



class PlaceOrderView(LoginRequiredMixin, View):
    def get(self, request, restaurant_id):
        restaurant = get_object_or_404(Restaurant, id=restaurant_id)
        order = Order.objects.create(user=request.user, restaurant=restaurant)
        return redirect('track_order', id=order.id)
    

class TrackOrderView(LoginRequiredMixin, TemplateView):
    template_name = 'order_tracking.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        order = get_object_or_404(Order, id=kwargs['id'])
        context['order'] = order

        context['restaurant'] = order.restaurant

        return context


class AddToCartView(View):
    def get(self, request, item_id):
        cart = request.session.get('cart', {})

        if str(item_id) in cart:
            cart[str(item_id)] += 1
        else:
            cart[str(item_id)] = 1

        request.session['cart'] = cart
        return redirect('cart')


class CartView(TemplateView):
    template_name = 'cart.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        cart = self.request.session.get('cart', {})
        items = []
        total = 0

        for item_id, quantity in cart.items():
            item = get_object_or_404(MenuItem, id=item_id)
            item.quantity = quantity
            item.total_price = item.price * quantity
            total += item.total_price
            items.append(item)

        context['items'] = items
        context['total'] = total
        return context


class RemoveFromCartView(View):
    def get(self, request, item_id):
        cart = request.session.get('cart', {})
        cart.pop(str(item_id), None)
        request.session['cart'] = cart
        return redirect('cart')

class ConfirmOrderView(LoginRequiredMixin, View):
    def get(self, request):
        cart = request.session.get('cart', {})
        if not cart:
            return redirect('cart')

        total = 0
        restaurant = None

        for item_id, quantity in cart.items():
            item = get_object_or_404(MenuItem, id=item_id)
            total += item.price * quantity
            restaurant = item.restaurant  # ✅ capture restaurant

        order = Order.objects.create(
            user=request.user,
            restaurant=restaurant,  # ✅ FIX
            total_amount=total
        )

        request.session['order_id'] = order.id
        return redirect('payment')



class PaymentView(LoginRequiredMixin, TemplateView):
    template_name = 'payment.html'

    def get(self, request, *args, **kwargs):
        # ✅ HANDLE REDIRECTS HERE
        order_id = request.session.get('order_id')
        if not order_id:
            return redirect('cart')

        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        order_id = self.request.session.get('order_id')
        order = get_object_or_404(Order, id=order_id)

        client = razorpay.Client(auth=(
            settings.RAZORPAY_KEY_ID,
            settings.RAZORPAY_KEY_SECRET
        ))

        razorpay_order = client.order.create({
            "amount": int(order.total_amount * 100),  # paise
            "currency": "INR",
            "payment_capture": 1
        })

        context['order'] = order
        context['razorpay_order'] = razorpay_order
        context['key'] = settings.RAZORPAY_KEY_ID
        return context

@csrf_exempt
def payment_success(request):
    order_id = request.session.get("order_id")

    if not order_id:
        return redirect("home")

    order = get_object_or_404(Order, id=order_id)

    # ✅ mark order as paid
    order.is_paid = True
    order.status = "placed"
    order.save()

    # ✅ clear cart
    request.session["cart"] = {}

    # ✅ IMPORTANT: MUST RETURN A RESPONSE
    return redirect("order_success", id=order.id)


@method_decorator(csrf_exempt, name='dispatch')
class UpdateLocationView(View):
    def post(self, request, order_id):
        data = json.loads(request.body)
        order = get_object_or_404(Order, id=order_id)

        order.delivery_lat = data['lat']
        order.delivery_lng = data['lng']
        order.save()

        return JsonResponse({"status": "location updated"})
    



class OrderSuccessView(LoginRequiredMixin, TemplateView):
    template_name = "order_confirm.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        order = get_object_or_404(Order, id=kwargs["id"])

        subtotal = order.total_amount                     # Decimal
        gst = (subtotal * Decimal("0.05")).quantize(Decimal("0.01"))
        total = subtotal + gst

        context.update({
            "order": order,
            "subtotal": subtotal,
            "gst": gst,
            "total": total,
            "delivery_time": "30–40 minutes"
        })

        return context
