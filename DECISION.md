# Tasarım Kararları

Bu dosya, projede verilen kararları ve gerekçelerini kayıt altına alır.

## 1. Hata yakalama: `except ValidationError`

- **Karar:** Satırı modele çevirirken oluşan hatalar yalnızca `ValidationError` ile yakalanır. Hatalı satır, satır numarasıyla loglanır ve atlanır.
- **Gerekçe:** `ValidationError` yalnızca veri hatalarını, yani modele uymayan değerleri yakalar. Kod ya da yapı hataları yakalanmaz ve program çöker. Örneğin yanlış bir sütun adı `KeyError` verir. Böylece hata gizlenmez. `except Exception` kullanılsaydı kod hataları da veri hatası gibi loglanıp sessizce atlanırdı.

## 2. Boş müşteri ID'si: `None`

- **Karar:** `Customer ID` boş geldiğinde modele `None` olarak verilir (`row["Customer ID"] or None`).
- **Gerekçe:** `Optional[str] = None` ifadesi "bu alan `None` olabilir" demektir. Boş metni (`''`) `None` değerine çevirmez, çünkü `''` geçerli bir `str` değeridir. `= None` varsayılanı yalnızca alan hiç verilmediğinde devreye girer. Bu yüzden dönüşüm, değer modele verilmeden önce yapılır. Böylece "müşteri yok" bilgisi "müşteri adı boş" bilgisiyle karışmaz.

## 3. Alan adı denetimi: `extra="forbid"`

- **Karar:** Model, tanımlı olmayan alan adlarını reddeder.
- **Gerekçe:** `pydantic` varsayılan olarak tanımadığı alanları sessizce yok sayar. `stock_desc` yerine `stock_description` yazılan bir yazım hatası bu yüzden yanıltıcı bir `Field required` hatasına dönüştü. `extra="forbid"` ayarıyla hata doğrudan adıyla görünür: `Extra inputs are not permitted`.

## 4. SKU bazında biriktirme

- **Karar:** Ciro, anahtarı SKU olan bir sözlükte `revenue[sku] = revenue.get(sku, Decimal("0")) + qty * price` kalıbıyla biriktirilir.
- **Gerekçe:** İlk denemede sabit anahtarlarla (`'stock_code'`, `'endorsement'`) `update` kullanıldığı için her satır aynı iki kaydın üzerine yazdı. Anahtar, SKU'nun kendisi olmalıdır. `get(sku, Decimal("0"))` sözlükte henüz olmayan bir SKU için toplamı 0'dan başlatır. Kaydı oluşturan ve güncelleyen kısım ise atama satırıdır (`revenue[sku] = ...`).

## 5. Para tipi: `Decimal`

- **Karar:** Birim fiyat ve ciro `Decimal` tipiyle tutulur.
- **Gerekçe:** `float` sayıları ikili sistemde saklar. 0.1 gibi bazı ondalık sayılar ikili sistemde tam ifade edilemez (örneğin `-17.700000000000003`) ve bu hata her toplamada birikir. `Decimal` sayıları 10 tabanında saklar, bu yüzden ondalık sayılar tam olarak tutulur.

## 6. Ürün dışı kodlar

- **Karar:** `NON_PRODUCT_CODES` kümesindeki kodlar ciro hesabına katılmaz: M, S, D, POST, DOT, BANK CHARGES, AMAZONFEE, PADS, B, CRUK.
- **Gerekçe:** Bu kodlar ürün değildir. Elle düzeltme, numune, indirim, posta ücreti, banka masrafı, komisyon ve alacak düzeltmesi gibi kayıtları temsil ederler ve SKU cirosunu bozarlar. Örneğin `B` kodunun toplamı tek başına -147.614,08'dir.

## 7. Ciro tanımı: Brüt satıştan net satışa geçiş (güncel)

- **Önceki karar (100 satırlık örneklem):** Brüt satış. `C` ile başlayan iptal faturaları hesaptan çıkarıldı. Gerekçe: Örneklemde iptallerin orijinal faturaları yoktu ve net hesap 32 SKU'yu eksiye düşürüyordu.
- **Neden değişti:** Tam veride (1.067.371 satır) iptal edilen faturaların orijinalleri çoğunlukla mevcut. Brüt hesapta iptal kaydı silindiği için hiç gerçekleşmemiş satışlar ciroya yazıldı. 23843 SKU'sunun 168.469,60 tutarındaki cirosunun tamamı, hemen iptal edilen tek bir 80.995 adetlik siparişten geliyordu ve bu ürün ilk 10'a girdi.
- **Yeni karar:** Net satış. İptaller (negatif miktarlı satırlar) toplamdan düşülür, böylece sipariş ve iptali birbirini götürür.
- **Kalan risk:** 22 SKU'nun toplamı eksi. En büyük eksi değer 20879 SKU'sunda: -126,00. Bunlar, orijinal faturası veri döneminden (Aralık 2009) önce kesilmiş iptaller. Etkileri küçük olduğu için olduğu gibi bırakıldı.
- **Not:** Brüt ya da net seçimi hesabın kırılımına (SKU ya da müşteri) değil, cevaplanan soruya bağlıdır. "Ne kazandık?" sorusunun cevabı net satış, "Ne kadar talep geldi?" sorusunun cevabı brüt satıştır.