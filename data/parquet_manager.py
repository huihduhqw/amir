# data/parquet_manager.py

from pathlib import Path

import polars as pl


OUTPUT_DIR = Path("Outputs")


PARQUET_FILES = {
    "debit": "df_debit.parquet",
    "credit": "df_credit.parquet",
    "persons": "df_persons.parquet",
    "summary": "df_summary.parquet",
}


def ensure_output_dir() -> Path:
    """
    ایجاد پوشه خروجی
    """

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    return OUTPUT_DIR


def parquet_path(name: str) -> Path:
    """
    مسیر فایل parquet
    """

    ensure_output_dir()

    if name not in PARQUET_FILES:
        raise ValueError(f"Dataset ناشناخته: {name}")

    return OUTPUT_DIR / PARQUET_FILES[name]


def exists(name: str) -> bool:
    """
    آیا فایل parquet وجود دارد؟
    """

    return parquet_path(name).exists()


def save_dataframe(
    df: pl.DataFrame,
    name: str,
) -> Path:
    """
    ذخیره یک DataFrame
    """

    path = parquet_path(name)

    df.write_parquet(path)

    return path


def load_dataframe(
    name: str,
) -> pl.DataFrame:
    """
    خواندن یک DataFrame
    """

    path = parquet_path(name)

    if not path.exists():
        raise FileNotFoundError(path)

    return pl.read_parquet(path)


def save_all(
    datasets: dict[str, pl.DataFrame],
) -> None:
    """
    ذخیره همه دیتاست‌ها
    """

    for name, df in datasets.items():

        save_dataframe(
            df,
            name,
        )


def load_all() -> dict[str, pl.DataFrame]:
    """
    خواندن همه دیتاست‌ها
    """

    result = {}

    for name in PARQUET_FILES:

        result[name] = load_dataframe(name)

    return result


def delete(name: str) -> None:
    """
    حذف یک parquet
    """

    path = parquet_path(name)

    if path.exists():
        path.unlink()


def delete_all() -> None:
    """
    حذف همه parquet ها
    """

    for name in PARQUET_FILES:

        delete(name)


def count_rows() -> dict[str, int]:
    """
    تعداد رکورد هر فایل
    """

    result = {}

    for name in PARQUET_FILES:

        if exists(name):

            result[name] = (
                load_dataframe(name)
                .height
            )

    return result


def file_sizes() -> dict[str, float]:
    """
    حجم فایل‌ها بر حسب MB
    """

    result = {}

    for name in PARQUET_FILES:

        path = parquet_path(name)

        if path.exists():

            result[name] = round(
                path.stat().st_size
                / 1024
                / 1024,
                2,
            )

    return result


def combine_transactions() -> pl.DataFrame:
    """
    ترکیب بدهکار و بستانکار
    """

    debit = (
        load_dataframe("debit")
        .with_columns(
            pl.lit("debit")
            .alias("transaction_type")
        )
    )

    credit = (
        load_dataframe("credit")
        .with_columns(
            pl.lit("credit")
            .alias("transaction_type")
        )
    )

    return pl.concat(
        [
            debit,
            credit,
        ],
        how="diagonal",
    )


def save_transactions() -> Path:
    """
    ذخیره فایل ترکیبی
    """

    df = combine_transactions()

    path = OUTPUT_DIR / "transactions.parquet"

    df.write_parquet(path)

    return path


def load_transactions() -> pl.DataFrame:
    """
    خواندن فایل ترکیبی
    """

    path = OUTPUT_DIR / "transactions.parquet"

    if not path.exists():
        raise FileNotFoundError(path)

    return pl.read_parquet(path)
from data.data_processor import process_excel
from data.parquet_manager import (
    save_all,
    load_dataframe,
    count_rows,
    file_sizes,
    combine_transactions,
    save_transactions,
    load_transactions,
)

path = r"D:\hadi\rahjo Project promotion\TestFiles\چهارگانه صبا .xls"

data = process_excel(path)

save_all(data)

print("=" * 50)
print("Rows")
print(count_rows())

print("=" * 50)
print("Sizes")
print(file_sizes())

print("=" * 50)
print("Debit")
print(load_dataframe("debit").head())

print("=" * 50)
print("Transactions")
tx = combine_transactions()
print(tx.shape)

save_transactions()

print("=" * 50)
print(load_transactions().shape)