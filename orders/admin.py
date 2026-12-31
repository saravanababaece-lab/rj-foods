
from django.contrib import admin
from .models import Food, Order, OrderItem


@admin.register(Food)
class FoodAdmin(admin.ModelAdmin):
    list_display = (
        'name', 'category', 'price', 'available',
    )
    list_filter = ('category', 'available')
    search_fields = ('name',)
    list_editable = ('price', 'available')
    


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'user', 'total',
        'payment_method', 'status', 'created_at'
    )
    list_filter = ('status', 'payment_method')
    list_editable = ('status',)
    inlines = [OrderItemInline]


admin.site.site_header = "Royal Foods Delivery Admin"
admin.site.site_title = "Royal Foods Admin"
admin.site.index_title = "Food Delivery Management"
