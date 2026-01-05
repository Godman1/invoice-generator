from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.http import HttpResponse
from urllib.parse import quote
from .models import Invoice
from .serializers import InvoiceSerializer
from .utils import generate_invoice_pdf
from django.urls import reverse


class InvoiceViewSet(viewsets.ModelViewSet):
    serializer_class = InvoiceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Invoice.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    
    @action(detail=True, methods=['get'])
    def generate_pdf(self, request, pk=None):
        """
        Generate and return PDF for the invoice.
        URL: /api/invoices/{id}/generate_pdf/
        """
        invoice = self.get_object()
        pdf_content = generate_invoice_pdf(invoice)
        
        filename = f"Invoice_{invoice.invoice_number}.pdf"
        
        response = HttpResponse(pdf_content, content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{filename}"'
        return response

    @action(detail=True, methods=['post'])
    def share(self, request, pk=None):
        """
        Share invoice via WhatsApp (link) or Email.
        Body: { "method": "whatsapp" | "email" }
        """
        invoice = self.get_object()
        method = request.data.get('method', 'whatsapp')
        
        if method == 'whatsapp':
            # Generate WhatsApp Link
            # format amount to 2 decimal places
            formatted_amount = f"{invoice.total_amount:,.2f}"
            
            # Construct download URL (pointing to the generate_pdf endpoint)
            # In production, this would be the frontend URL or a public S3 link
            pdf_path = reverse('invoice-generate-pdf', args=[invoice.pk])
            pdf_url = request.build_absolute_uri(pdf_path)
            
            message = (
                f"Hello {invoice.client.name}, here is your invoice {invoice.invoice_number} "
                f"for {invoice.user.currency}{formatted_amount}. "
                f"Please pay by {invoice.due_date}. "
                f"View Invoice: {pdf_url}"
            )
            
            # Encode the message properly for URL
            encoded_message = quote(message)
            
            # Simple phone sanitization
            phone = invoice.client.phone.replace(' ', '').replace('-', '').replace('+', '')
            
            whatsapp_url = f"https://wa.me/{phone}?text={encoded_message}"
            
            return Response({'whatsapp_url': whatsapp_url})
            
        elif method == 'email':
            # Trigger email sending (Background task preferred in production)
            # from .utils import send_invoice_email
            # send_invoice_email(invoice)
            return Response({'message': 'Email sent (simulated)'})
            
        return Response({'error': 'Invalid method'}, status=400)
