import pandas as pd 

temp_file = pd.read_excel("dataSource\\online_retail_II.xlsx")
#print(temp_file.head())
cancel_invoices = temp_file[temp_file['Invoice'].astype('str').str.startswith('C')]
null_customers = temp_file[temp_file['Customer ID'].isnull()]
normal_transactions = temp_file[~temp_file['Invoice'].astype('str').str.startswith('C') & ~temp_file['Customer ID'].isnull()]


cancel_invoices_smp = cancel_invoices.sample(n=33, random_state=42)
null_customers_smp = null_customers.sample(n=33, random_state=42)
normal_transactions_smp = normal_transactions.sample(n=33, random_state=42)
sample_data = pd.concat([normal_transactions_smp, null_customers_smp, cancel_invoices_smp], ignore_index=True)

sample_data.to_csv("sample_data.csv",index=False)