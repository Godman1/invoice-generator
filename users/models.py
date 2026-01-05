from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    business_name = models.CharField(max_length=255, blank=True, help_text="Name of the business for invoices")
    logo = models.ImageField(upload_to='logos/', blank=True, null=True)
    currency = models.CharField(max_length=3, default='NGN', help_text="Currency code (e.g., NGN, USD)")
    
    # Bank Details
    bank_name = models.CharField(max_length=255, blank=True, help_text="Bank Name (e.g. GTBank)")
    account_number = models.CharField(max_length=20, blank=True, help_text="Account Number")
    account_name = models.CharField(max_length=255, blank=True, help_text="Account Name")

    def __str__(self):
        return self.username
