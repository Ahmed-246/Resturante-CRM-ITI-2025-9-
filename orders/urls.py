from django.urls import path
from . import views

app_name = 'orders'
urlpatterns = [
    path('', views.order_list, name='order_list'),
    path('create/step1/', views.order_create_step1, name='order_create_step1'),
    path('create/step2/<uuid:order_id>/', views.order_create_step2, name='order_create_step2'),
    path('<uuid:order_id>/', views.order_detail, name='order_detail'),
    path('<uuid:order_id>/delete/', views.order_delete, name='order_delete'),
]
