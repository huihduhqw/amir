from data.data_processor import process_excel
from reports.excel_report import export_excel

path = r"TestFiles\چهارگانه صبا .xls"

tables = process_excel(path)

export_excel(
    tables,
    "output.xlsx",
)

print("Done.")