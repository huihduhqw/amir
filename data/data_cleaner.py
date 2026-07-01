import polars as pl

from utils.date_utils import shamsi_str_to_gregorian_date
def clean_strings(df: pl.DataFrame) -> pl.DataFrame:
    """
    پاکسازی تمام ستون‌های متنی
    """

    string_columns = [
        c
        for c, t in zip(df.columns, df.dtypes)
        if t == pl.String
    ]

    expressions = []

    for col in string_columns:

        expressions.append(
            pl.col(col)
            .str.strip_chars()
            .str.replace_all("ي", "ی")
            .str.replace_all("ك", "ک")
            .str.replace_all(r"\s+", " ")
            .alias(col)
        )

    return df.with_columns(expressions)
def clean_numeric(
    df: pl.DataFrame,
    columns: list[str],
) -> pl.DataFrame:
    """
    تبدیل ستون‌های عددی
    """

    expressions = []

    for col in columns:

        if col not in df.columns:
            continue

        expressions.append(
            pl.col(col)
            .cast(pl.String)
            .str.replace_all(",", "")
            .str.replace_all(" ", "")
            .replace("", None)
            .cast(pl.Int64, strict=False)
            .alias(col)
        )

    return df.with_columns(expressions)
def add_gregorian_date(
    df: pl.DataFrame,
    source_column: str,
) -> pl.DataFrame:
    """
    تبدیل تاریخ شمسی به میلادی
    """

    if source_column not in df.columns:
        return df

    dates = [
        shamsi_str_to_gregorian_date(x)
        for x in df[source_column].to_list()
    ]

    return df.with_columns(
        pl.Series(
            "miladi_date",
            dates,
        )
    )