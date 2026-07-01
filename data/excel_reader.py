from pathlib import Path

import pandas as pd
import polars as pl

from config.columns import (
    DEBIT_COLUMNS,
    CREDIT_COLUMNS,
    PERSON_COLUMNS,
    SUMMARY_COLUMNS,
)


SHEETS = {
    "بدهکاری": {
        "aliases": [
            "بدهکاری",
            "بدهكاري",
        ],
        "columns": DEBIT_COLUMNS,
    },
    "بستانکاری": {
        "aliases": [
            "بستانکاری",
            "بستانكاري",
        ],
        "columns": CREDIT_COLUMNS,
    },
    "مشخصات مرتبطین": {
        "aliases": [
            "مشخصات مرتبطین",
        ],
        "columns": PERSON_COLUMNS,
    },
    "خلاصه مرتبطین": {
        "aliases": [
            "خلاصه مرتبطین",
        ],
        "columns": SUMMARY_COLUMNS,
    },
}


def normalize(text):
    return (
        str(text)
        .replace("ي", "ی")
        .replace("ك", "ک")
        .replace("‌", "")
        .strip()
    )
def get_engine(file_path: str | Path) -> str:
    """
    انتخاب موتور مناسب برای خواندن فایل Excel
    """

    suffix = Path(file_path).suffix.lower()

    if suffix == ".xls":
        return "xlrd"

    if suffix in (".xlsx", ".xlsm"):
        return "openpyxl"

    raise ValueError(f"فرمت فایل پشتیبانی نمی‌شود: {suffix}")
def find_sheet(excel: pd.ExcelFile, sheet_key: str) -> str:
    """
    پیدا کردن نام واقعی شیت
    """

    aliases = SHEETS[sheet_key]["aliases"]

    normalized_sheets = {
        normalize(name): name
        for name in excel.sheet_names
    }

    for alias in aliases:

        alias = normalize(alias)

        if alias in normalized_sheets:
            return normalized_sheets[alias]

    raise ValueError(
        f"شیت '{sheet_key}' پیدا نشد.\n"
        f"شیت‌های موجود:\n{excel.sheet_names}"
    )
def find_header(df: pd.DataFrame, expected_columns: int) -> int:
    """
    پیدا کردن ردیف Header
    """

    for idx in range(min(10, len(df))):

        row = df.iloc[idx].fillna("")

        count = sum(
            1
            for value in row
            if str(value).strip() != ""
        )

        if count >= expected_columns:
            return idx

    raise ValueError("Header پیدا نشد.")
def read_sheet(
    file_path: str | Path,
    sheet_key: str,
) -> pl.DataFrame:
    """
    خواندن یک شیت و تبدیل به Polars
    """

    engine = get_engine(file_path)

    excel = pd.ExcelFile(
        file_path,
        engine=engine,
    )

    sheet = find_sheet(
        excel,
        sheet_key,
    )

    expected_columns = len(
        SHEETS[sheet_key]["columns"]
    )

    raw = pd.read_excel(
        file_path,
        sheet_name=sheet,
        header=None,
        dtype=str,
        engine=engine,
    )

    header = find_header(
        raw,
        expected_columns,
    )

    df = pd.read_excel(
        file_path,
        sheet_name=sheet,
        header=header,
        dtype=str,
        engine=engine,
    )

    df = df.iloc[:, :expected_columns]

    df.columns = SHEETS[sheet_key]["columns"]

    return pl.from_pandas(df)
def load_excel(file_path: str | Path) -> dict[str, pl.DataFrame]:
    """
    خواندن کل فایل اکسل
    """

    return {
        "debit": read_sheet(file_path, "بدهکاری"),
        "credit": read_sheet(file_path, "بستانکاری"),
        "persons": read_sheet(file_path, "مشخصات مرتبطین"),
        "summary": read_sheet(file_path, "خلاصه مرتبطین"),
    }