## Bugün Ne öğrendim ? 

- Yazdığım functionlarda, kullandığım argumanların tip belirteçleri, kodun çalışmasına bir etki etmiyor. Bunlar daha çok projeyi kullanan-calıştıran veya katkıda bulunacak diğer developerlar için bir rehber-kılavuz görevi görüyor. 

- Bir fonksiyon sonucunda, bir class objesi return oluyor ise, output da buna bir tip vermemize gerek yoktur, direkt Model adı verebiliriz. Bkz. ```def parse_row(row:dict[str, Any]) -> SalesModel: ```

- Bir functiona input olarak, bir dosya dizini veriyor isek, ```: str``` şeklinde tip belirteci yapabiliriz. ```| os.PathLike``` ile functiona, dosya yolunu belirten bir ```str``` ifadenin yanında, ```pathlib.Path``` gibi dosya yolu temsil eden nesneleri de kabul ettiğini belirtir.

- Bir functionda, input veya outpu aşamasında bir dictionary yapısı var ise, dictionary yapısındaki Key ve Value çiftlerinin data type larına göre girdi verilir. Bkz . ```dict[str, Decimal]```
Ayrıca, Function içinde bir dictionary tanımlaması yapılacak ise, ```revenue : dict[str, Decimal] = {}``` satırındaki gibi, ```sözlük adi : dict[<type1>, <type2>] = {}``` yapısı kullanılır. Süslü parantez, boş sözlükleri tanımlamak için kullanılan bir araçtır. 

- Bir sözlük yapısında Decimal datatype kullanıldı ise işlem içinde de ```Decimal("0")``` gibi kullanılmalıdır. Bkz . ```revenue[sale.stock_code] = revenue.get(sale.stock_code,Decimal("0")) + sale.sales_qty * sale.unit_price```

- Tip belirteçlerinin doğruluğunu test etmek için de, mypy kütüphanesi kullanılır ve, ```mypy src``` gibi ```mypy "klasör ismi" ```yapısı ile tip belirteçleri doğrulanır. 


Soru 1 : "revenue[sale.stock_code] = revenue.get(sale.stock_code,Decimal("0")) + sale.sales_qty * sale.unit_price" satırında,  "Decimal("0")" ifadesi neden eklendi ? Neden sadece 0 yazılmadı ?