from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer)
from reportlab.lib.styles import (getSampleStyleSheet)
import os

def export_pdf(content, filename):
    os.makedirs(
        "downloads",
        exist_ok=True
    )
    filename = (
        f"downloads/{filename}"
    )
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()
    elements = []
    for line in content.split("\n"):
        elements.append(
            Paragraph(line, styles["Normal"])
        )
        elements.append(
            Spacer(1, 6)
        )
    doc.build(elements)
    return filename