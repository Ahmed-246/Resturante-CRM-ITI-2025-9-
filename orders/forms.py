from django import forms
from django.forms.models import BaseInlineFormSet, inlineformset_factory
from .models import Order, OrderItem


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['customer']


class OrderItemForm(forms.ModelForm):
    class Meta:
        model = OrderItem
        fields = ['item', 'quantity']


class BaseOrderItemFormSet(BaseInlineFormSet):
    """
    Custom inline formset base class that enforces:
    - If a form has any non-deletion data, 'item' is required.
    - Quantity must be present and > 0 when an item is present.
    """
    def clean(self):
        super().clean()

        # Stop if there are already form errors to avoid duplicate messages
        if any(self.errors):
            return

        for form in self.forms:
            cleaned = getattr(form, 'cleaned_data', None)
            if not cleaned:
                continue

            # Skip forms marked for deletion
            if cleaned.get('DELETE'):
                continue

            item = cleaned.get('item')
            quantity = cleaned.get('quantity')

            # If any field is filled (item or quantity) we consider the form not empty.
            # Enforce that item must be present.
            if (item is None) and (quantity is not None and quantity != ''):
                form.add_error('item', 'This field is required.')
                form.empty_permitted = False

            # If item is present, quantity must be > 0
            if item:
                if quantity is None:
                    form.add_error('quantity', 'Quantity is required.')
                    form.empty_permitted = False
                else:
                    try:
                        if int(quantity) <= 0:
                            form.add_error('quantity', 'Quantity must be greater than 0.')
                            form.empty_permitted = False
                    except (ValueError, TypeError):
                        form.add_error('quantity', 'Enter a valid integer quantity.')
                        form.empty_permitted = False


# Export a proper inline formset bound to Order -> OrderItem
OrderItemFormSet = inlineformset_factory(
    Order,
    OrderItem,
    form=OrderItemForm,
    formset=BaseOrderItemFormSet,
    extra=1,
    can_delete=True
)
