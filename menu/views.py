from django.shortcuts import render, redirect, get_object_or_404
from .models import Item
from .forms import ItemForm

def item_list(request):
    """
    Displays a list of all menu items.
    """
    items = Item.objects.all()
    context = {'items': items}
    return render(request, 'menu/item_list.html', context)

def item_create(request):
    """
    Handles creating a new menu item.
    """
    form = ItemForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('menu:item_list')
    context = {'form': form, 'title': 'Add New Item'}
    return render(request, 'menu/item_form.html', context)

def item_update(request, pk):
    """
    Handles updating an existing menu item.
    """
    item = get_object_or_404(Item, pk=pk)
    form = ItemForm(request.POST or None, instance=item)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('menu:item_list')
    context = {'form': form, 'title': f'Edit {item.name}'}
    return render(request, 'menu/item_form.html', context)

def item_delete(request, pk):
    """
    Handles deleting a menu item.
    """
    item = get_object_or_404(Item, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('menu:item_list')
    context = {'item': item}
    return render(request, 'menu/item_confirm_delete.html', context)

# We'll need a form for this. Create a new file: menu/forms.py
