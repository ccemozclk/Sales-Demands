# Sales Revenue CLI

## Ne yapar?

- Sales Revenue CLI, online_retail_II veri setinin CSV formatını girdi olarak alır. Bu input verisetini satır satır okuyarak, her bir satırı bir class objesine(SalesModel) dönüştürür. 
- Her bir satırdan gelen kolonlar sırası ile Invoice, StockCode, Description, Quantity, InvoiceDate, Price, Customer ID, Country

- Liste içindeki salesmodel objeleri, ilk olarak veri setindeki Invoice(Fatura No) kolonunda 'C' ile başlayan ve 'Cancelled Invoice' olan kayıtları refere eden satırları ; sonrasında Stock Code(Urun Kodu) kolonunda "M", "S", "D", "POST", "DOT", "BANK CHARGES", "AMAZONFEE" gibi aslında bir ürün kodunu refere etmeyen satış verilerini filtreler. 

- Tüm bu işlemlerden sonra, veri setinde yer alan her bir Sales Model objesindeki Stock Code değerinin Quantity ve UnitPrice değerlerini çarparak, "Stock Code : Revenue" çiftlerinden oluşan bir sözlük oluşturur. En son olarak da, bu sözlükteki Stock Code değerleri, Revenue Değerlerine göre Descending sıralanır ve en üstte kalan 10 ürün filtrelenir. 

- *Not* : Ciro brüt olarak hesaplanır; gerekçesi için DECISIONS.md dosyasına bakın.

## Kurulum

- 1. ```py -m venv .venv``` ile sanal ortam oluşturulur. (macOS/Linux için ```python3 -m venv .venv```)
- 2. ```.venv\Scripts\activate``` ile sanal ortam aktifleştirilir ( macOS/Linux için ```source .venv/bin/activate```)
- 3. Son olarak, projede kullanılan kütüphaneleri ilgili projeye kurmak için, ```pip install -r requirements.txt``` satırı çalıştırılır. 


## Kullanım

-   Sales Revenue CLI çalıştırmak için, 

- ```python -m src.main *datapath*```

## Test
- Testleri çalıştırmak için, ```python -m pytest -v```
- Functionlarda tip belirteçlerini denetlemek için,```mypy src``` komutları çalıştırılır. 