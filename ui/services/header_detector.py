import pandas as pd


HEADER_KEYWORDS = [
    "کد",
    "حساب",
    "شماره",
    "مبلغ",
    "بدهکار",
    "بستانکار",
    "تاریخ",
    "گردش",
    "شعبه",
    "بانک",
]


def detect_header(uploaded_file, max_rows=10):

    preview = pd.read_excel(
        uploaded_file,
        header=None,
        nrows=max_rows,
    )

    best_row = 0
    best_score = 0

    for i in range(len(preview)):

        score = 0

        for cell in preview.iloc[i]:

            text = str(cell)

            for keyword in HEADER_KEYWORDS:

                if keyword in text:
                    score += 1

        if score > best_score:

            best_score = score
            best_row = i

    uploaded_file.seek(0)

    return pd.read_excel(
        uploaded_file,
        header=best_row,
    )