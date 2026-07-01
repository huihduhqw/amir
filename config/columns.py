"""
تعریف نام ستون‌های استاندارد سامانه ناظر
تمام ماژول‌های پروژه فقط باید از این فایل استفاده کنند.
"""

# ==============================
# شیت بدهکاری
# ==============================

DEBIT_COLUMNS = [
    "beneficiary_person_id",
    "beneficiary_account_no",
    "beneficiary_bank_name",
    "terminal_number",
    "beneficiary_person_name",
    "transaction_amount",
    "document_number",
    "user_code",
    "branch_code",
    "document_description",
    "transaction_time",
    "shamsi_date",
    "row",
    "customer_bank_name",
    "customer_account_no",
]

# ==============================
# شیت بستانکاری
# ==============================

CREDIT_COLUMNS = [
    "beneficiary_person_id",
    "beneficiary_account_no",
    "beneficiary_bank_name",
    "beneficiary_person_name",
    "transaction_amount",
    "document_number",
    "user_code",
    "branch_code",
    "document_description",
    "transaction_time",
    "shamsi_date",
    "row",
    "customer_bank_name",
    "customer_account_no",
]

# ==============================
# مشخصات مرتبطین
# ==============================

PERSON_COLUMNS = [
    "bank_name",
    "account_no",
    "occupation",
    "phone_number",
    "address",
    "person_id",
    "birth_date",
    "card_id",
    "fathers_name",
    "nationality",
    "last_name",
    "name",
    "row",
]

# ==============================
# خلاصه مرتبطین
# ==============================

SUMMARY_COLUMNS = [
    "total_credits",
    "total_debits",
    "full_name",
    "person_id",
]

# ==============================
# نام شیت‌ها
# ==============================

SHEET_NAMES = {
    "debit": "بدهکاری",
    "credit": "بستانکاری",
    "persons": "مشخصات مرتبطین",
    "summary": "خلاصه مرتبطین",
}

# ==============================
# ستون‌های مشترک
# ==============================

COMMON_COLUMNS = {
    "person_id": "person_id",
    "amount": "transaction_amount",
    "account": "beneficiary_account_no",
    "bank": "beneficiary_bank_name",
    "date": "shamsi_date",
    "time": "transaction_time",
}