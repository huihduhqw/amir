"""
تنظیمات اصلی سامانه ناظر
"""

from pathlib import Path

# -------------------------------
# مسیر اصلی پروژه
# -------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

# -------------------------------
# پوشه‌های اصلی
# -------------------------------

OUTPUT_DIR = BASE_DIR / "Outputs"

PARQUET_DIR = OUTPUT_DIR / "parquet"

REPORT_DIR = OUTPUT_DIR / "reports"

GRAPH_DIR = OUTPUT_DIR / "graphs"

EXPORT_DIR = OUTPUT_DIR / "exports"

LOG_DIR = OUTPUT_DIR / "logs"

MODEL_DIR = BASE_DIR / "models"

ASSET_DIR = BASE_DIR / "assets"

AI_DIR = BASE_DIR / "ai"

# -------------------------------
# فایل‌های داده
# -------------------------------

TRANSACTION_FILE = PARQUET_DIR / "df_bed_df_bes.parquet"

PERSON_FILE = PARQUET_DIR / "df_m_m.parquet"

SUMMARY_FILE = PARQUET_DIR / "df_kh_m.parquet"

MODEL_FILE = AI_DIR / "suspicious_model.pkl"

# -------------------------------
# تنظیمات عمومی
# -------------------------------

APP_NAME = "سامانه ناظر"

APP_VERSION = "2.0"

CURRENCY_DIVISOR = 10

NIGHT_START = 23

NIGHT_END = 5

DEFAULT_RISK_THRESHOLD = 0.80

DEFAULT_TOP_N = 20

# -------------------------------
# رنگ‌های نمودار
# -------------------------------

PRIMARY_COLOR = "#0d6efd"

SUCCESS_COLOR = "#198754"

WARNING_COLOR = "#ffc107"

DANGER_COLOR = "#dc3545"

INFO_COLOR = "#0dcaf0"