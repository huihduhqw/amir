import re


COLUMN_MAP = {

    # -------------------------
    # Person
    # -------------------------
    "کدملی": "person_id",
    "کدملیطرف": "person_id",

    # -------------------------
    # Source Account
    # -------------------------
    "شمارهحسابکارتشبا": "customer_account_no",
    "حسابمبدا": "customer_account_no",

    # -------------------------
    # Destination Account
    # -------------------------
    "شمارهحساب": "beneficiary_account_no",
    "حساب": "beneficiary_account_no",
    "حسابمقصد": "beneficiary_account_no",

    # -------------------------
    # Bank
    # -------------------------
    "بانک": "beneficiary_bank_name",
    "بانکمقصد": "beneficiary_bank_name",
    "بانک1": "beneficiary_bank_name",

    # -------------------------
    # Amount
    # -------------------------
    "مبلغ": "transaction_amount",
    "مبلغبدهکار": "transaction_amount",
    "مبلغبستانکار": "transaction_amount",
    "مبلغتراکنش": "transaction_amount",

    # -------------------------
    # Date
    # -------------------------
    "تاریخ": "shamsi_date",
    "تاریختراکنش": "shamsi_date",
}


def clean_name(text: str) -> str:

    text = str(text)

    text = text.replace("ي", "ی")
    text = text.replace("ك", "ک")

    text = text.replace("/", "")
    text = text.replace("\\", "")
    text = text.replace("-", "")
    text = text.replace("_", "")

    text = re.sub(r"\s+", "", text)

    text = text.strip().lower()

    return text


def normalize_columns(df):

    rename = {}

    for col in df.columns:

        key = clean_name(col)

        if key in COLUMN_MAP:

            rename[col] = COLUMN_MAP[key]

    return df.rename(columns=rename)