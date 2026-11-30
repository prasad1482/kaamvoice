
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from app.schemas import QuotationSaved


def generate_quotation_pdf(
    quotation: QuotationSaved
) -> BytesIO:

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    elements = []

    green = colors.HexColor("#164E3B")

    styles["Title"].textColor = green

    elements.append(
        Paragraph("KaamVoice", styles["Title"])
    )

    elements.append(
        Paragraph(
            "SERVICE QUOTATION",
            styles["Heading2"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            f"<b>Quotation ID:</b> KV-{quotation.id:04d}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"<b>Date:</b> "
            f"{quotation.created_at.strftime('%d %b %Y')}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 15))

    elements.append(
        Paragraph(
            f"<b>Prepared for:</b> "
            f"{escape(quotation.customer_name)}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph("Scope of Work", styles["Heading2"])
    )

    elements.append(
        Paragraph(
            escape(
                quotation.description
                or quotation.service_type
            ),
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 25))

    table_data = [
        ["Service", "Amount (INR)"],
        [
            Paragraph(
                escape(quotation.service_type.title()),
                styles["Normal"]
            ),
            f"{quotation.final_amount:,.2f}"
        ],
        [
            "Total Quotation",
            f"{quotation.final_amount:,.2f}"
        ]
    ]

    table = Table(
        table_data,
        colWidths=[330, 180]
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), green),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),
        ("BACKGROUND", (0, -1), (-1, -1),
         colors.HexColor("#E8F5EE")),
        ("ALIGN", (1, 0), (1, -1), "RIGHT"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 14),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
        ("LINEBELOW", (0, 1), (-1, 1), 0.5,
         colors.lightgrey)
    ]))

    elements.append(table)
    elements.append(Spacer(1, 25))

    elements.append(
        Paragraph(
            "Note: This is a service quotation, "
            "not a tax invoice. Applicable taxes "
            "are not included.",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 40))

    elements.append(
        Paragraph(
            "Generated using KaamVoice",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            "Speak your work. Grow your business.",
            styles["Italic"]
        )
    )

    document.build(elements)

    buffer.seek(0)

    return buffer
