from pathlib import Path

import polars as pl

from data.excel_reader import load_excel
from data.data_cleaner import (
    clean_strings,
    clean_numeric,
    add_gregorian_date,
)


NUMERIC_COLUMNS = {
    "debit": [
        "transaction_amount",
    ],
    "credit": [
        "transaction_amount",
    ],
    "summary": [
        "total_credits",
        "total_debits",
    ],
}


DATE_COLUMNS = {
    "debit": "shamsi_date",
    "credit": "shamsi_date",
    "persons": "birth_date",
}


def process_excel(file_path: str | Path) -> dict[str, pl.DataFrame]:

    data = load_excel(file_path)

    for key, df in data.items():

        df = clean_strings(df)

        if key in NUMERIC_COLUMNS:
            df = clean_numeric(
                df,
                NUMERIC_COLUMNS[key],
            )

        if key in DATE_COLUMNS:
            df = add_gregorian_date(
                df,
                DATE_COLUMNS[key],
            )

        data[key] = df

    return data