"""
مدیریت مسیرهای پروژه
"""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

OUTPUTS = PROJECT_ROOT / "Outputs"

PARQUET = OUTPUTS / "parquet"
REPORTS = OUTPUTS / "reports"
GRAPHS = OUTPUTS / "graphs"
EXPORTS = OUTPUTS / "exports"
LOGS = OUTPUTS / "logs"

AI = PROJECT_ROOT / "ai"
MODELS = PROJECT_ROOT / "models"
ASSETS = PROJECT_ROOT / "assets"

TRANSACTION_PARQUET = PARQUET / "df_bed_df_bes.parquet"
PERSON_PARQUET = PARQUET / "df_m_m.parquet"
SUMMARY_PARQUET = PARQUET / "df_kh_m.parquet"

SUSPICIOUS_MODEL = AI / "suspicious_model.pkl"


def create_directories():
    """ایجاد پوشه‌های مورد نیاز پروژه"""

    folders = [
        OUTPUTS,
        PARQUET,
        REPORTS,
        GRAPHS,
        EXPORTS,
        LOGS,
        AI,
        MODELS,
        ASSETS,
    ]

    for folder in folders:
        folder.mkdir(parents=True, exist_ok=True)