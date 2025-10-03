from django.db import models, transaction
from django.db.models import Max
from decimal import Decimal
import uuid
from menu.models import Item
from customers.models import Customer


class Order(models.Model):
    """
    Model representing a customer's order.
    - order_id: UUID primary key
    - sequential_id: user-facing incremental integer (unique). Initially nullable for migrations.
    """
    order_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    sequential_id = models.IntegerField(unique=True, null=True, blank=True)

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='orders')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        """
        Assign a sequential_id on first save, using a transaction and row lock to avoid race conditions.
        """
        if not self.sequential_id:
            # Use a DB transaction and select_for_update to avoid concurrent same sequential_id
            with transaction.atomic():
                # Lock the last Order row (if any) to ensure sequential_id increments safely.
                last = Order.objects.select_for_update().order_by('-sequential_id').first()
                max_id = last.sequential_id if (last and last.sequential_id) else 0
                self.sequential_id = max_id + 1

        super().save(*args, **kwargs)

    def get_display_id(self):
        """
        Returns the user-friendly sequential ID for display. Falls back to first 8 chars of UUID.
        """
        return self.sequential_id or str(self.order_id)[:8]

    def get_total_price(self):
        """
        Calculates the total price of the order by summing up all OrderItem prices.
        Uses Decimal for safe money arithmetic.
        """
        total = Decimal('0.00')
        for item in self.items.select_related('item').all():
            total += item.get_total_price()
        return total

    def __str__(self):
        return f"Order #{self.get_display_id()} by {self.customer}"


class OrderItem(models.Model):
    """
    Model representing an item within an order.
    """
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)

    def get_total_price(self):
        """
        Calculates the total price for this order line using Decimal.
        Assumes Item.price is stored as a DecimalField.
        """
        # Ensure types are Decimal
        price = self.item.price if self.item and self.item.price is not None else Decimal('0.00')
        return price * Decimal(self.quantity)

    def __str__(self):
        return f"{self.quantity} x {self.item.name} for Order #{self.order.get_display_id()}"
