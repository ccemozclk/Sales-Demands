# 1. dataSource/online_retail_II.xlsx dosyasını iki sayfasıyla birlikte oku
# 2. Sayfaları alt alta birleştir
# 3. Toplam satır sayısını yazdır
# 4. dataSource/full_data.csv olarak kaydet (index olmadan)

import sys
import os
import pandas as pd



page1 = pd.read_excel('C:\\Users\\pc\\Desktop\\projects\\Sprint_Project\\dataSource\\online_retail_II.xlsx', sheet_name= 'Year 2009-2010')
page2 = pd.read_excel('C:\\Users\\pc\\Desktop\\projects\\Sprint_Project\\dataSource\\online_retail_II.xlsx', sheet_name= 'Year 2010-2011')

fully_data = pd.concat([page1, page2],ignore_index=True)

print(fully_data.shape[0])

fully_data.to_csv('dataSource/full_data.csv',index=False)

