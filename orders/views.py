
from decimal import Decimal

from django.shortcuts import (
    render, redirect, get_object_or_404
)
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.views.decorators.http import require_POST
from django.db import transaction
from django.db.models import Q
from django.contrib import messages

from .models import Food, Order, OrderItem
from .forms import RegisterForm, CheckoutForm
from django.db.models import Avg, Count, Value
from django.db.models.functions import Coalesce


def home(request):
    foods = Food.objects.filter(available=True)

    search = request.GET.get('search', '')
    category = request.GET.get('category', '')
    rating = request.GET.get('rating', '')

    if search:
        foods = foods.filter(
            Q(name__icontains=search) |
            Q(description__icontains=search)
        )

    if category:
        foods = foods.filter(category=category)

    if rating:
        foods = foods.filter(rating__gte=Decimal(rating))
        foods = Food.objects.annotate(
    average_rating=Coalesce(
        Avg("ratings__rating"),
        Value(0.0)
    ),
    rating_count=Count("ratings")
)

    return render(request, 'home.html', {
        'foods': foods,
        'categories': Food.CATEGORIES
    })

    


def register(request):
    form = RegisterForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('home')

    return render(request, 'register.html', {
        'form': form
    })


@require_POST
def add_to_cart(request, food_id):
    food = get_object_or_404(
        Food, id=food_id, available=True
    )

    cart = request.session.get('cart', {})
    key = str(food.id)

    cart[key] = cart.get(key, 0) + 1
    request.session['cart'] = cart

    messages.success(request, 'Food added to cart!')
    return redirect('home')


@require_POST
def remove_from_cart(request, food_id):
    cart = request.session.get('cart', {})
    key = str(food_id)

    if key in cart:
        del cart[key]

    request.session['cart'] = cart
    return redirect('cart')


def get_cart_items(request):
    cart = request.session.get('cart', {})
    items = []
    total = Decimal('0.00')

    foods = Food.objects.filter(
        id__in=cart.keys(),
        available=True
    )

    for food in foods:
        quantity = cart[str(food.id)]
        subtotal = food.price * quantity
        total += subtotal

        items.append({
            'food': food,
            'quantity': quantity,
            'subtotal': subtotal
        })

    return items, total


def cart_view(request):
    items, total = get_cart_items(request)

    return render(request, 'cart.html', {
        'items': items,
        'total': total
    })


@login_required
def checkout(request):
    items, total = get_cart_items(request)

    if not items:
        messages.error(request, 'Your cart is empty.')
        return redirect('cart')

    form = CheckoutForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():

        with transaction.atomic():
            order = form.save(commit=False)
            order.user = request.user
            order.total = total
            order.save()

            for item in items:
                OrderItem.objects.create(
                    order=order,
                    food=item['food'],
                    quantity=item['quantity'],
                    price=item['food'].price
                )

        request.session['cart'] = {}

        messages.success(
            request, 'Order placed successfully!'
        )

        return redirect('history')

    return render(request, 'checkout.html', {
        'form': form,
        'items': items,
        'total': total
    })


@login_required
def order_history(request):
    orders = Order.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'history.html', {
        'orders': orders
    })
