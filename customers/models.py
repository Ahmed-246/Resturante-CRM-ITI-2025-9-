from django.db import models

class Customer(models.Model):
    """
    Model representing a customer.
    """
    name = models.CharField(max_length=200)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.name
