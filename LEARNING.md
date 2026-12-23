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

    -> Cunku bir döngü içinde satır satır işlem yapılırken, sales = [parse_row(row)] şeklinde bir tanımlama yaptığımızda, her bir satırda sales isimli list öğesi yeniden oluşturulur. Bizim amacımız ise function başında oluşturulan sales değişkenine satır satır ekleme yapmak. Ama bu şekilde yaptığımızda her bir satırda sales listesi oluşturulur ama birsonraki satır eklenmez. 
    revenue.update({...}) yapmanın sakıncası ise, döngüde yer alan ilk stock code değeri için bir kere revenue değeri hesaplanır ancak, update işlemi ile her defasında sadece tek bir stock code için güncelleme yapılıp durulur . Bu da liste öğesi oluşturmak veya dictionary öğesi oluşturmak yerine tek bir stock kodunun revenue değerini güncelleyip durur. 


* Kurallar: Önce cevabı kâğıda yaz, sonra kodu çalıştırıp kontrol et.

1. Çıktı tahmini
```
totals = {}
for sku, amount in [("A", 2), ("B", 3), ("A", 5)]:
    totals = {sku: amount}
print(totals)
```
-> {"A" : 5, "B" : 3}

-> totals = totals.get(sku,0) + totals[sku]

Bu kod ne yazdırır? Ardından tek bir satırı değiştirerek çıktının {'A': 7, 'B': 3} olmasını sağla.

2. Hata ayıklama

```
def load(path):
    with open(path) as f:
        reader = csv.DictReader(f)
    return [row for row in reader]
```
Bu fonksiyon çalışır mı? Çalışmazsa hangi hatayı verir ve neden? Düzelt.


--> Çalışmaz, çünkü with open ile dosyayı açıp reader ile okuyucu tanımlıyoruz. Sonrasında okunan satırlara hiç bir şey yapmadan file kapanıyor. 

--> 
```
def load(path):
    lines = []
    with open(path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            lines.append(row)
    return lines
```
3. Senaryo

CSV dosyasındaki "Quantity" sütununun adı "Qty" olarak değişti. "parse_row" fonksiyonu "except Exception" bloğunun içinde çağrılıyor.

Program çöker mi? -> Hayır
Ekrana ne yazdırır? -> Muhtemelen parse_row functionu içinde quantity olduğu için böyle bir satır bulamadığını belirten bir exception döndürür. 
except ValidationError kullanılsaydı ne olurdu? -> Burada, daha önce denediğim bir şekilde böyle bir kolon olmadığını belirten bir doğrulama hatası döndürür. 
Hangisi daha iyi, neden? -> Validation Error döndürmek daha doğru. Çünkü, model tanımlamada yapılan bir tanım ve veri uyuşmazlığını yakalar;gizlemeden programı çökertir. 

## 23 Aralık: Ne öğrendim?

1. Bir döngüde biriktirme kalıbı. Dün öğrendiğimi sandığım konuda bugün yine hata yaptım ama bugün daha kalıcı şekilde zihnimde kaldığını hissediyorum. 
Bir döngüde yer alan `x= ....` şeklinde atamalarda, x değişkeninin değeri her bir turda tekrardan değiştirilir. Bu durumun önüne geçip, her atamada değeri değiştirmek yerine biriktirme yapmak için, sözlük tipinde, key'in değerinde güncelleme yapılır. Bunun için, 
```
for k,v in abc : 
    d[k] = d.get(k,0) + v
```
gibi bir yapı kurulur . Eğer bir liste içinde eleman eklemesi yapılacak ise, mesela bir listeye bir döngü ile satır satır eleman eklemesi yapılırken, liste.appen(....) kalıbı kullanılır.

2. d[k] ve d.get(k,0) farkı, normalde bir dictionary de eğer d[k] ile k key'inin değerini çağırmak istediğimizde sözlük içinde k şeklinde bir key değeri yok ise, KeyError döndürür. Ancak, d.get(k,0) yaptığımızda, bir dictionary içinde k şeklinde bir key yok ise varsayılan olarak 0 döndürür. SQL de yer alan ISNULL(VALUE, ALTERNATE ) yapısına benzer. 

3. DictReader dosyayı geç okur, bir csv.Dictreader ile değişken tanımlaması yaptığını varsay. Bu durumda, csv.Dictreader ile tanımlanan bir değişken hiç bir şekilde ilgili dosyadan bir satır okuması yapmaz. Satır okuması, for döngüsü ile csv.DictReader ile tanımlanan değişken değerleri satırları kullanılarak okunur. Eğer satır satır , döngü ile okunacak veri için, for döngüsü, with bloğunun dışında yer alıyor ise, dosya direkt kapanır ve  "Value Error: I/O operation on closed File" yani dosya çoktan kapandı hatası döner. 

4. KeyError ve ValidationError farkı, bir csv veya farklı bir veri kaynağında var olmayan bir kolon isminden kaynaklanan hata, model henüz oluşmadan önce `row['Quantity']` satırında, `KeyError` olarak ortaya çıkar. `ValidationError` ise, yalnızca kolon içindeki değer modelde tanımlanan veri tipine/veri yapısına uyumsamadığında ortaya çıkar . `except ValidationError` bloğu `KeyError` hatasını yakalamaz;PROGRAM ÇÖKER, YAPI HATASI GIZLENMEMIS OLUR. 

5. **Çalışma yöntemi:** Tahmin et → çalıştır → karşılaştır.
   Emin olmadığımda tahmin etmem, iki satırlık bir deneme
   yaparım.