from analysis.scenario_registry import SCENARIOS


def recommend_scenarios(df):

    columns = set(df.columns)

    print("===== AI COLUMNS =====")
    print(columns)
    print("======================")

    recommended = set()
    reasons = []

    # ---------------- مبلغ ----------------

    if "transaction_amount" in columns:

        recommended.update([
            "scenario_01",
            "scenario_03",
            "scenario_07",
            "scenario_09",
        ])

        reasons.append("ستون مبلغ تراکنش موجود است.")

        try:

            max_amount = df["transaction_amount"].max()

            if max_amount > 100_000_000:

                reasons.append(
                    f"بیشترین مبلغ تراکنش {max_amount:,.0f} ریال است."
                )

        except Exception:
            pass

    # ---------------- حساب ----------------

    if (
        "customer_account_no" in columns
        and
        "beneficiary_account_no" in columns
    ):

        recommended.update([
            "scenario_05",
            "scenario_06",
            "scenario_08",
            "scenario_10",
            "scenario_11",
            "scenario_12",
            "scenario_13",
        ])

        reasons.append("حساب مبدا و مقصد در فایل وجود دارد.")

    # ---------------- شخص ----------------

    if "person_id" in columns:

        recommended.add("scenario_02")

        try:

            missing = df["person_id"].isna().sum()

            if missing > 0:

                reasons.append(
                    f"{missing} رکورد فاقد کد ملی است."
                )

            else:

                reasons.append(
                    "تمام رکوردها دارای کد ملی هستند."
                )

        except Exception:
            pass

    # ---------------- بانک ----------------

    if "beneficiary_bank_name" in columns:

        recommended.add("scenario_04")

        reasons.append("نام بانک مقصد موجود است.")

    scenarios = [
        s
        for s in SCENARIOS
        if s["id"] in recommended
    ]

    return {

        "recommended": scenarios,

        "reasons": reasons,

        "risk_level": _risk_level(len(recommended))

    }


def _risk_level(score):

    if score >= 10:
        return "HIGH"

    if score >= 6:
        return "MEDIUM"

    return "LOW"