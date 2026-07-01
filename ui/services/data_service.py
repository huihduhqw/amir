from ui.services.state import get_dataframe


def dashboard_stats():

    df = get_dataframe()

    if df is None or df.empty:

        return {
            "persons": 0,
            "transactions": 0,
            "credits": 0,
            "debits": 0,
        }

    stats = {
        "persons": 0,
        "transactions": len(df),
        "credits": 0,
        "debits": 0,
    }

    columns = [str(c).strip() for c in df.columns]

    # تعداد اشخاص
    if "کدملی" in columns:
        stats["persons"] = df["کدملی"].nunique()

    elif "شماره حساب" in columns:
        stats["persons"] = df["شماره حساب"].nunique()

    # جمع واریز
    if "مبلغ بستانکار" in columns:
        stats["credits"] = df["مبلغ بستانکار"].fillna(0).sum()

    # جمع برداشت
    if "مبلغ بدهکار" in columns:
        stats["debits"] = df["مبلغ بدهکار"].fillna(0).sum()

    return stats