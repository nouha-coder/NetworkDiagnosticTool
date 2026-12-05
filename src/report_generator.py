from datetime import datetime
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def safe_text(value):
    return escape(str(value if value is not None else "N/A"))


def generate_pdf_report(results, network_info=None):
    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=15 * mm,
        leftMargin=15 * mm,
        topMargin=15 * mm,
        bottomMargin=15 * mm
    )

    styles = getSampleStyleSheet()
    content = []

    content.append(
        Paragraph("Network Diagnostic Tool", styles["Title"])
    )

    content.append(
        Paragraph("Network Diagnostic Report", styles["Heading2"])
    )

    content.append(
        Paragraph(
            "Generated on: "
            + datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 15))

    total = len(results)
    online = sum(
        1 for item in results
        if item["status"] == "Online"
    )
    no_response = total - online

    summary = [
        ["Total computers", "Online", "No response"],
        [str(total), str(online), str(no_response)]
    ]

    summary_table = Table(
        summary,
        colWidths=[55 * mm, 55 * mm, 55 * mm]
    )

    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365D")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))

    content.append(summary_table)
    content.append(Spacer(1, 18))

    if network_info:
        content.append(
            Paragraph("Local Network Information", styles["Heading2"])
        )

        network_data = [
            ["Property", "Value"],
            ["Hostname", safe_text(network_info.get("hostname"))],
            ["Local IP", safe_text(network_info.get("local_ip"))],
            ["Default Gateway", safe_text(network_info.get("gateway"))],
            ["Operating System", safe_text(network_info.get("operating_system"))],
            ["Platform", safe_text(network_info.get("platform"))]
        ]

        network_table = Table(
            network_data,
            colWidths=[55 * mm, 110 * mm]
        )

        network_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#D9E2F3")),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("PADDING", (0, 0), (-1, -1), 6)
        ]))

        content.append(network_table)
        content.append(Spacer(1, 18))

    content.append(
        Paragraph("Computer Diagnostic Results", styles["Heading2"])
    )

    data = [[
        "Computer",
        "IP Address",
        "Status",
        "Latency",
        "Packet Loss"
    ]]

    for item in results:
        latency = item.get("average_latency")

        data.append([
            safe_text(item.get("name")),
            safe_text(item.get("ip")),
            safe_text(item.get("status")),
            f"{latency:.2f} ms" if latency is not None else "N/A",
            f"{item.get('packet_loss', 'N/A')}%"
        ])

    results_table = Table(
        data,
        repeatRows=1,
        colWidths=[35 * mm, 35 * mm, 30 * mm, 35 * mm, 35 * mm]
    )

    results_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365D")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 7),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("PADDING", (0, 0), (-1, -1), 6)
    ]))

    content.append(results_table)
    content.append(Spacer(1, 18))

    content.append(
        Paragraph("DNS Reverse Lookup and TCP Port Scan", styles["Heading2"])
    )

    for item in results:
        content.append(
            Paragraph(
                f"<b>{safe_text(item.get('name'))} - "
                f"{safe_text(item.get('ip'))}</b>",
                styles["Normal"]
            )
        )

        dns = item.get("dns", {})
        dns_hostname = dns.get("hostname") or "No hostname found"

        content.append(
            Paragraph(
                f"DNS hostname: {safe_text(dns_hostname)}",
                styles["Normal"]
            )
        )

        port_data = [["Port", "Status"]]

        for port in item.get("ports", []):
            port_data.append([
                str(port.get("port", "N/A")),
                safe_text(port.get("status"))
            ])

        port_table = Table(
            port_data,
            colWidths=[40 * mm, 60 * mm]
        )

        port_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#D9E2F3")),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("PADDING", (0, 0), (-1, -1), 6)
        ]))

        content.append(port_table)
        content.append(Spacer(1, 12))

    document.build(content)

    buffer.seek(0)
    return buffer.getvalue()