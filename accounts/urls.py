from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('cart/', views.cart, name="cart"),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),

    path("checkout/", views.checkout, name="checkout"),
    path('cart/update/<int:item_id>/<str:action>/', views.update_cart, name='update_cart'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('payment/', views.payment_success, name="payment_success"),
    path('about/', views.about_view, name="about"),
]
