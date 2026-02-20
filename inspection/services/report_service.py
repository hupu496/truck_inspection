from django.template.loader import render_to_string
from weasyprint import HTML
from django.conf import settings
import os


def generate_pdf(inspection):
    html_string = render_to_string("report.html", {"inspection": inspection})
    pdf_file = os.path.join(settings.MEDIA_ROOT, f"reports/{inspection.id}.pdf")
    HTML(string=html_string).write_pdf(pdf_file)
    return pdf_file