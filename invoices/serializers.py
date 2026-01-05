from rest_framework import serializers
from .models import Invoice, InvoiceItem
from decimal import Decimal

class InvoiceItemSerializer(serializers.ModelSerializer):
    amount = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = InvoiceItem
        fields = ('id', 'description', 'quantity', 'unit_price', 'amount')

class InvoiceSerializer(serializers.ModelSerializer):
    items = InvoiceItemSerializer(many=True)
    subtotal = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    discount = serializers.DecimalField(max_digits=10, decimal_places=2, required=False)
    total_amount = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    amount_paid = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    balance_due = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = Invoice
        fields = (
            'id', 'invoice_number', 'client', 'issue_date', 'due_date', 
            'status', 'notes', 'items', 'subtotal', 'discount', 'total_amount', 'amount_paid', 'balance_due'
        )
        read_only_fields = ('invoice_number',) # Auto-generated logic could go here, or just user input

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        
        # Auto-generate Invoice Number
        # Format: INV-{USER_ID}-{COUNT+1}
        user = self.context['request'].user
        count = Invoice.objects.filter(user=user).count() + 1
        validated_data['invoice_number'] = f"INV-{user.id}-{count:04d}"
        
        invoice = Invoice.objects.create(**validated_data)
        
        for item_data in items_data:
            InvoiceItem.objects.create(invoice=invoice, **item_data)
        
        # Force refresh to ensure total_amount calculation sees the new items
        invoice.refresh_from_db() 
            
        return invoice

    def update(self, instance, validated_data):
        items_data = validated_data.pop('items', None)
        
        # Update standard fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        # Update items if provided (Full replace approach for simplicity)
        if items_data is not None:
            instance.items.all().delete()
            for item_data in items_data:
                InvoiceItem.objects.create(invoice=instance, **item_data)
        
        return instance
