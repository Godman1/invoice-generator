from django.db import models
from django.conf import settings
from clients.models import Client
from decimal import Decimal

class Invoice(models.Model):
    STATUS_CHOICES = [
        ('DRAFT', 'Draft'),
        ('SENT', 'Sent'),
        ('PARTIALLY_PAID', 'Partially Paid'),
        ('PAID', 'Paid'),
        ('OVERDUE', 'Overdue'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='invoices')
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='invoices')
    invoice_number = models.CharField(max_length=50, help_text="Unique invoice identifier (e.g. INV-001)")
    issue_date = models.DateField()
    due_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='DRAFT')
    notes = models.TextField(blank=True, help_text="Notes for the client (e.g. Bank Details)")
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, help_text="Discount amount")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-issue_date']
        unique_together = ['user', 'invoice_number'] # Unique invoice numbers for a specific user

    @property
    def subtotal(self):
        return sum(item.amount for item in self.items.all())

    @property
    def total_amount(self):
        return self.subtotal - self.discount

    # Deprecated/Legacy compatibility properties
    @property
    def amount_paid(self):
        return Decimal('0.00')

    @property
    def balance_due(self):
        return self.total_amount

    def __str__(self):
        return f"{self.invoice_number} - {self.client.name}"


class InvoiceItem(models.Model):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name='items')
    description = models.CharField(max_length=255)
    quantity = models.DecimalField(max_digits=10, decimal_places=2, default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    @property
    def amount(self):
        return self.quantity * self.unit_price

    def __str__(self):
        return f"{self.description} ({self.quantity} x {self.unit_price})"
