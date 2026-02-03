from .models import Order

def latest_order(request):
    if request.user.is_authenticated:
        return {
            'latest_order': Order.objects.filter(user=request.user).last()
        }
    return {}
