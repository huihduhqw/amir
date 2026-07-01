from reportlab.platypus import SimpleDocTemplate
from reportlab.platypus import Table
from reportlab.platypus import TableStyle
from reportlab.lib import colors


def export_pdf(
    summary_df,
    output_path="report.pdf",
):
    """
    ساخت گزارش PDF
    """

    doc = SimpleDocTemplate(output_path)

    data = [
        list(summary_df.columns)
    ]

    data.extend(
        summary_df.rows()
    )

    table = Table(data)

    table.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 1, colors.black),
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ]
        )
    )

    doc.build(
        [
            table,
        ]
    )

    print(
        f"PDF saved -> {output_path}"
    )