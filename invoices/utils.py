from django.template.loader import render_to_string
from django.conf import settings
import os

try:
    import weasyprint
    WEASYPRINT_AVAILABLE = True
except OSError:
    WEASYPRINT_AVAILABLE = False
    print("WARNING: WeasyPrint dependencies (GTK3) not found. PDF generation disabled.")

def generate_invoice_pdf(invoice):
    """
    Generates a PDF for the given invoice object.
    Returns the PDF content as bytes.
    """
    if not WEASYPRINT_AVAILABLE:
        # Return a simple text fallback or raise error
        return f"PDF Generation unavailable. Please install GTK3 libraries.".encode('utf-8')

    # Context for the template
    context = {'invoice': invoice}
    
    # Render HTML from template
    html_string = render_to_string('invoices/invoice_pdf.html', context)
    
    # Generate PDF
    pdf_file = weasyprint.HTML(string=html_string, base_url=str(settings.BASE_DIR)).write_pdf()
    
    return pdf_file
