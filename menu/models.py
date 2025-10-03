from django.db import models

class Item(models.Model):
    """
    Model representing a menu item.
    """
    name = models.CharField(max_length=200, unique=True)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name
