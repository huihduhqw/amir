from pathlib import Path

import pandas as pd
import polars as pl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter


SHEET_TITLES = {
    "debit": "بدهکاری",
    "credit": "بستانکاری",
    "persons": "مشخصات مرتبطین",
    "summary": "خلاصه مرتبطین",
}


HEADER_FILL = PatternFill(
    fill_type="solid",
    start_color="1F4E78",
)

HEADER_FONT = Font(
    bold=True,
    color="FFFFFF",
)

HEADER_ALIGNMENT = Alignment(
    horizontal="center",
    vertical="center",
)


def export_excel(
    tables: dict[str, pl.DataFrame],
    output_path: str | Path,
) -> None:

    output_path = Path(output_path)

    with pd.ExcelWriter(
        output_path,
        engine="openpyxl",
    ) as writer:

        for key, df in tables.items():

            sheet_name = SHEET_TITLES.get(
                key,
                key,
            )

            pdf = df.to_pandas()

            pdf.to_excel(
                writer,
                sheet_name=sheet_name,
                index=False,
            )

            ws = writer.sheets[sheet_name]

            ws.freeze_panes = "A2"

            ws.auto_filter.ref = ws.dimensions

            for cell in ws[1]:

                cell.fill = HEADER_FILL
                cell.font = HEADER_FONT
                cell.alignment = HEADER_ALIGNMENT

            for column_cells in ws.columns:

                length = max(
                    len(str(cell.value))
                    if cell.value is not None
                    else 0
                    for cell in column_cells
                )

                ws.column_dimensions[
                    get_column_letter(
                        column_cells[0].column
                    )
                ].width = min(
                    max(length + 2, 12),
                    40,
                )

    print(
        f"Excel saved -> {output_path}"
    )