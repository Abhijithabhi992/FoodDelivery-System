from django.contrib import admin
from django.utils.html import mark_safe
from .models import Restaurant, MenuItem


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'rating', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name',)


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'restaurant', 'price', 'is_available', 'image_preview')
    list_filter = ('restaurant', 'is_available')
    search_fields = ('name', 'restaurant__name')
    readonly_fields = ('image_preview',)

    def image_preview(self, obj):
        if obj.image:
            return mark_safe(
                f'<img src="{obj.image.url}" width="80" height="60" style="object-fit:cover; border-radius:6px;" />'
            )
        return "No Image"

    image_preview.short_description = "Image"
