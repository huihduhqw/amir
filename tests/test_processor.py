from data.data_processor import process_excel

path = r"D:\hadi\rahjo Project promotion\TestFiles\چهارگانه صبا .xls"

data = process_excel(path)

for name, df in data.items():

    print("=" * 60)
    print(name)
    print(df.shape)
    print(df.columns)
    print(df.head())