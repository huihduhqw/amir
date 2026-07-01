from data.data_processor import process_excel
from data.parquet_manager import (
    save_all,
    load_dataframe,
    count_rows,
    file_sizes,
    combine_transactions,
    save_transactions,
    load_transactions,
)

path = r"D:\hadi\rahjo Project promotion\TestFiles\چهارگانه صبا .xls"

data = process_excel(path)

save_all(data)

print("=" * 50)
print("Rows")
print(count_rows())

print("=" * 50)
print("Sizes")
print(file_sizes())

print("=" * 50)
print("Debit")
print(load_dataframe("debit").head())

print("=" * 50)
print("Transactions")
tx = combine_transactions()
print(tx.shape)

save_transactions()

print("=" * 50)
print(load_transactions().shape)