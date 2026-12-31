

from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('register/', views.register, name='register'),

    path('login/', auth_views.LoginView.as_view(
        template_name='login.html'
    ), name='login'),

    path('logout/', auth_views.LogoutView.as_view(),
         name='logout'),

    path('cart/', views.cart_view, name='cart'),

    path('cart/add/<int:food_id>/',
         views.add_to_cart, name='add_to_cart'),

    path('cart/remove/<int:food_id>/',
         views.remove_from_cart,
         name='remove_from_cart'),

    path('checkout/', views.checkout, name='checkout'),

    path('history/', views.order_history, name='history'),
]
