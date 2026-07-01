from __future__ import annotations

from pathlib import Path

import polars as pl

from data.excel_reader import load_excel


class DataLoader:
    """
    Entry point برای ورود داده‌های اکسل.

    خروجی همیشه یک دیکشنری استاندارد از DataFrameهای Polars است.
    """

    def __init__(self, file_path: str | Path):
        self.file_path = Path(file_path)

    def load(self) -> dict[str, pl.DataFrame]:
        if not self.file_path.exists():
            raise FileNotFoundError(self.file_path)

        return load_excel(self.file_path)

    @staticmethod
    def get_transactions(data: dict[str, pl.DataFrame]) -> pl.DataFrame:
        debit = data.get("debit")
        credit = data.get("credit")

        if debit is None or credit is None:
            raise ValueError("Debit/Credit sheets not loaded.")

        debit = debit.with_columns(
            pl.lit("DEBIT").alias("transaction_type")
        )

        credit = credit.with_columns(
            pl.lit("CREDIT").alias("transaction_type")
        )

        return pl.concat(
            [debit, credit],
            how="diagonal_relaxed",
        )

    @staticmethod
    def get_related_persons(
        data: dict[str, pl.DataFrame],
    ) -> pl.DataFrame:
        return data.get("persons", pl.DataFrame())

    @staticmethod
    def get_summary(
        data: dict[str, pl.DataFrame],
    ) -> pl.DataFrame:
        return data.get("summary", pl.DataFrame())