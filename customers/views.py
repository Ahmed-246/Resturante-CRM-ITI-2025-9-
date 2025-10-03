from django.shortcuts import render, redirect, get_object_or_404
from .models import Customer
from .forms import CustomerForm

def customer_list(request):
    """
    Displays a list of all customers.
    """
    customers = Customer.objects.all()
    context = {'customers': customers}
    return render(request, 'customers/customer_list.html', context)

def customer_detail(request, pk):
    """
    Displays the details of a specific customer, including their orders.
    """
    customer = get_object_or_404(Customer, pk=pk)
    # The related_name 'orders' is defined in the Order model ForeignKey
    orders = customer.orders.all()
    context = {'customer': customer, 'orders': orders}
    return render(request, 'customers/customer_detail.html', context)

def customer_create(request):
    """
    Handles creating a new customer.
    """
    form = CustomerForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('customers:customer_list')
    context = {'form': form, 'title': 'Add New Customer'}
    return render(request, 'customers/customer_form.html', context)

def customer_update(request, pk):
    """
    Handles updating an existing customer.
    """
    customer = get_object_or_404(Customer, pk=pk)
    form = CustomerForm(request.POST or None, instance=customer)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('customers:customer_list')
    context = {'form': form, 'title': f'Edit {customer.name}'}
    return render(request, 'customers/customer_form.html', context)

def customer_delete(request, pk):
    """
    Handles deleting a customer.
    """
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        customer.delete()
        return redirect('customers:customer_list')
    context = {'customer': customer}
    return render(request, 'customers/customer_confirm_delete.html', context)
