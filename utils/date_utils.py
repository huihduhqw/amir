from datetime import datetime

import jdatetime


def shamsi_str_to_gregorian_date(date_str: str):
    """
    تبدیل تاریخ شمسی به datetime میلادی
    """

    if date_str is None:
        return None

    date_str = str(date_str).strip()

    if date_str == "":
        return None

    try:

        y, m, d = map(int, date_str.split("/"))

        return (
            jdatetime.date(y, m, d)
            .togregorian()
        )

    except Exception:
        return None