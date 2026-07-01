import pandas as pd
import polars as pl

from ui.services.column_mapper import normalize_columns


def preprocess(df: pd.DataFrame):

    # -----------------------------
    # استانداردسازی نام ستون‌ها
    # -----------------------------
    df = normalize_columns(df)

    # -----------------------------
    # یکتا کردن نام ستون‌ها
    # -----------------------------
    cols = []
    counter = {}

    for c in df.columns:

        c = str(c).strip()

        if c in counter:
            counter[c] += 1
            cols.append(f"{c}_{counter[c]}")
        else:
            counter[c] = 0
            cols.append(c)

    df.columns = cols

    print(df.columns.tolist())

    # -----------------------------
    # ستون‌های متنی
    # -----------------------------
    text_columns = [
        "person_id",
        "customer_account_no",
        "beneficiary_account_no",
        "beneficiary_bank_name",
        "shamsi_date",
    ]

    for col in text_columns:
        if col in df.columns:
            df[col] = df[col].fillna("").astype(str)

    # -----------------------------
    # مبلغ
    # -----------------------------
    if "transaction_amount" in df.columns:

        df["transaction_amount"] = (
            df["transaction_amount"]
            .astype(str)
            .str.replace(",", "", regex=False)
            .str.replace("٬", "", regex=False)
        )

        df["transaction_amount"] = pd.to_numeric(
            df["transaction_amount"],
            errors="coerce",
        ).fillna(0)

    # -----------------------------
    # تبدیل به Polars
    # -----------------------------
    pl_df = pl.from_pandas(df)

    debit = pl_df
    credit = pl_df

    # -----------------------------
    # Persons
    # -----------------------------
    if "person_id" in pl_df.columns:
        persons = pl_df.select("person_id").unique()
    else:
        persons = pl.DataFrame({"person_id": []})

    # -----------------------------
    # Summary
    # -----------------------------
    if (
        "person_id" in pl_df.columns
        and "transaction_amount" in pl_df.columns
    ):

        summary = (
            pl_df
            .group_by("person_id")
            .agg(
                [
                    pl.col("transaction_amount")
                    .sum()
                    .alias("total_debits"),

                    pl.col("transaction_amount")
                    .sum()
                    .alias("total_credits"),
                ]
            )
        )

    else:

        summary = pl.DataFrame(
            schema={
                "person_id": pl.String,
                "total_debits": pl.Float64,
                "total_credits": pl.Float64,
            }
        )

    return debit, credit, persons, summary