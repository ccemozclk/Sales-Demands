import pandas as pd

df = pd.read_csv('dataSource/sample_data.csv')

df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
df['Price'] = pd.to_numeric(df['Price'], errors='coerce')
df = df.dropna(subset=['Quantity', 'Price'])

df['Revenue'] = df['Quantity'] * df['Price']
print(df.groupby('StockCode')['Revenue'].sum()['22079'])