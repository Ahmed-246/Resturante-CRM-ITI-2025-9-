"""
URL configuration for restaurant_system project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Include the URL files from each of our apps
    path('menu/', include('menu.urls')),
    path('customers/', include('customers.urls')),
    path('orders/', include('orders.urls')),
]
