# Django urls.py
from django.urls import path
from .views import cart_view

urlpatterns = [
  path('cart/', cart_view, name='cart'),
]

# views.py
from django.shortcuts import render

def cart_view(request):
  return render(request, 'cart.html')