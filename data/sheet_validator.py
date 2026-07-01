"""
اعتبارسنجی فایل Excel سامانه ناظر
"""

from pathlib import Path

from openpyxl import load_workbook


REQUIRED_SHEETS = [
    "بدهکاری",
    "بستانکاری",
    "مشخصات مرتبطین",
    "خلاصه مرتبطین",
]


class ExcelValidationError(Exception):
    """خطاهای مربوط به اعتبارسنجی فایل اکسل"""
    pass


def validate_excel_file(file_path: str | Path) -> bool:
    """
    بررسی اولیه فایل Excel
    """

    file_path = Path(file_path)

    # -------------------------
    # وجود فایل
    # -------------------------

    if not file_path.exists():
        raise ExcelValidationError(
            f"فایل پیدا نشد:\n{file_path}"
        )

    # -------------------------
    # پسوند فایل
    # -------------------------

    if file_path.suffix.lower() not in (".xlsx", ".xlsm", ".xls"):
        raise ExcelValidationError(
            "فرمت فایل معتبر نیست."
        )

    # -------------------------
    # باز کردن فایل
    # -------------------------

    try:

        workbook = load_workbook(
            filename=file_path,
            read_only=True,
            data_only=True,
        )

    except Exception as e:

        raise ExcelValidationError(
            f"خطا در خواندن فایل:\n{e}"
        )

    sheet_names = workbook.sheetnames

    # -------------------------
    # تعداد شیت‌ها
    # -------------------------

    if len(sheet_names) != 4:

        raise ExcelValidationError(
            f"تعداد شیت‌ها باید ۴ باشد.\n"
            f"تعداد موجود: {len(sheet_names)}"
        )

    # -------------------------
    # بررسی نام شیت‌ها
    # -------------------------

    missing = []

    for sheet in REQUIRED_SHEETS:

        if sheet not in sheet_names:

            missing.append(sheet)

    if missing:

        raise ExcelValidationError(
            "شیت‌های زیر وجود ندارند:\n"
            + "\n".join(missing)
        )

    workbook.close()

    return True