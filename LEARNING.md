## Bugün Ne öğrendim ? 

- Yazdığım functionlarda, kullandığım argumanların tip belirteçleri, kodun çalışmasına bir etki etmiyor. Bunlar daha çok projeyi kullanan-calıştıran veya katkıda bulunacak diğer developerlar için bir rehber-kılavuz görevi görüyor. 

- Bir fonksiyon sonucunda, bir class objesi return oluyor ise, output da buna bir tip vermemize gerek yoktur, direkt Model adı verebiliriz. Bkz. ```def parse_row(row:dict[str, Any]) -> SalesModel: ```

- Bir functiona input olarak, bir dosya dizini veriyor isek, ```: str``` şeklinde tip belirteci yapabiliriz. ```| os.PathLike``` ile functiona, dosya yolunu belirten bir ```str``` ifadenin yanında, ```pathlib.Path``` gibi dosya yolu temsil eden nesneleri de kabul ettiğini belirtir.

- Bir functionda, input veya outpu aşamasında bir dictionary yapısı var ise, dictionary yapısındaki Key ve Value çiftlerinin data type larına göre girdi verilir. Bkz . ```dict[str, Decimal]```
Ayrıca, Function içinde bir dictionary tanımlaması yapılacak ise, ```revenue : dict[str, Decimal] = {}``` satırındaki gibi, ```sözlük adi : dict[<type1>, <type2>] = {}``` yapısı kullanılır. Süslü parantez, boş sözlükleri tanımlamak için kullanılan bir araçtır. 

- Bir sözlük yapısında Decimal datatype kullanıldı ise işlem içinde de ```Decimal("0")``` gibi kullanılmalıdır. Bkz . ```revenue[sale.stock_code] = revenue.get(sale.stock_code,Decimal("0")) + sale.sales_qty * sale.unit_price```

- Tip belirteçlerinin doğruluğunu test etmek için de, mypy kütüphanesi kullanılır ve, ```mypy src``` gibi ```mypy "klasör ismi" ```yapısı ile tip belirteçleri doğrulanır. 


* Soru 1 : "revenue[sale.stock_code] = revenue.get(sale.stock_code,Decimal("0")) + sale.sales_qty * sale.unit_price" satırında,  "Decimal("0")" ifadesi neden eklendi ? Neden sadece 0 yazılmadı ?

 -> Cunku, .get() metodunda, .get(key, value) şeklinde bir yapı vardır. key ile sözlükteki key değerine göre değeri getirilir mesela bizim yapımızda revenue.get(sale.stock_code) yapıldığında, sale modelindeki ilgili satırdaki stok kodunun revenue değeri getirilmiş olur ancak, bir ürün kodu henüz bu revenue sözlüğünde yer almayabilir. Varsayılan değer verilmezse get metodu None döndürür. None + Decimal işlemi de TypeError hatası verir. Varsayılan değerin asıl sebebi bu.. Böylece sözlük içinde henüz yer almayan bir stock_code değerinin revenue değeri Decimal("0") olarak gelecektir. 
 Decima("0") şeklinde datatype belirtmesinin amacı ise, revenue sözlüğü tanımlanırken dict[str, Decimal] olacak şekilde tanımlandığı içindir. 



* Soru 2: Bir döngüde sonuçları biriktirirken neden sales = [parse_row(row)] ya da revenue.update({...}) gibi atamalar yanlış sonuç verir? Doğru biriktirme kalıbı nedir? (Bu hatayı 3 kez yaptım: update, main içindeki sale değişkeni ve load_sales.)


* Kurallar: Önce cevabı kâğıda yaz, sonra kodu çalıştırıp kontrol et.

1. Çıktı tahmini
```
totals = {}
for sku, amount in [("A", 2), ("B", 3), ("A", 5)]:
    totals = {sku: amount}
print(totals)
```

Bu kod ne yazdırır? Ardından tek bir satırı değiştirerek çıktının {'A': 7, 'B': 3} olmasını sağla.

2. Hata ayıklama

```
def load(path):
    with open(path) as f:
        reader = csv.DictReader(f)
    return [row for row in reader]
```

Bu fonksiyon çalışır mı? Çalışmazsa hangi hatayı verir ve neden? Düzelt.

3. Senaryo

CSV dosyasındaki "Quantity" sütununun adı "Qty" olarak değişti. "parse_row" fonksiyonu "except Exception" bloğunun içinde çağrılıyor.

Program çöker mi?
Ekrana ne yazdırır?
except ValidationError kullanılsaydı ne olurdu?
Hangisi daha iyi, neden?