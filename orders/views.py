from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.views.decorators.http import require_http_methods
from .models import Order, OrderItem
from .forms import OrderForm, OrderItemFormSet
from customers.models import Customer


def order_list(request):
    """
    Displays a list of all orders.
    """
    orders = Order.objects.select_related('customer').all().order_by('-created_at')
    context = {'orders': orders}
    return render(request, 'orders/order_list.html', context)


@require_http_methods(["GET", "POST"])
def order_create_step1(request):
    """
    Step 1: choose an existing customer.
    """
    customers = Customer.objects.all().order_by('name')
    if request.method == 'POST':
        customer_id = request.POST.get('customer')
        if customer_id:
            customer = get_object_or_404(Customer, id=customer_id)
            order = Order.objects.create(customer=customer)
            return redirect('orders:order_create_step2', order_id=order.order_id)
    context = {'customers': customers}
    return render(request, 'orders/order_form_step1.html', context)


@require_http_methods(["GET", "POST"])
def order_create_step2(request, order_id):
    """
    Step 2: add/edit/delete OrderItems.
    """
    order = get_object_or_404(Order, order_id=order_id)

    if request.method == 'POST':
        formset = OrderItemFormSet(request.POST, instance=order)
        if formset.is_valid():
            formset.save()
            return redirect('orders:order_detail', order_id=order.order_id)
    else:
        formset = OrderItemFormSet(instance=order)

    from menu.models import Item as MenuItem
    context = {
        'order': order,
        'formset': formset,
        'menu_items': MenuItem.objects.all().order_by('name'),
    }
    return render(request, 'orders/order_form_step2.html', context)


def order_detail(request, order_id):
    """
    Shows order details.
    """
    order = get_object_or_404(Order, order_id=order_id)
    context = {'order': order}
    return render(request, 'orders/order_detail.html', context)


@require_http_methods(["GET", "POST"])
def order_delete(request, order_id):
    """
    Deletes an order.
    """
    order = get_object_or_404(Order, order_id=order_id)
    if request.method == 'POST':
        order.delete()
        return redirect('orders:order_list')
    context = {'order': order}
    return render(request, 'orders/order_confirm_delete.html', context)
