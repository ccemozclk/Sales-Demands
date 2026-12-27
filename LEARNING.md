# LEARNING

**Çalışma yöntemi:** Tahmin et → çalıştır → karşılaştır. Emin olmadığımda tahmin etmem, iki satırlık bir deneme yaparım. Her oturumun sonunda 3 soru yazarım, bir sonraki oturumun başında bu soruları koda bakmadan cevaplarım.

---

## 21 Aralık: Tip belirteçleri

- Tip belirteçleri kodun çalışmasını etkilemez. Python bunları çalışma sırasında kontrol etmez. Belirteçler, kodu okuyan, kullanan ya da projeye katkı veren geliştiriciler için bir kılavuzdur.
- Tip belirteçlerinin doğruluğunu `mypy` kontrol eder: `mypy src` (genel yapı: `mypy <klasör>`).
- Bir fonksiyon bir model nesnesi döndürüyorsa, dönüş tipi olarak modelin adı yazılır. Sınıfın kendisi bir tiptir: `def parse_row(row: dict[str, Any]) -> SalesModel:`
- Dosya yolu alan bir parametre için `str` yeterlidir. `str | os.PathLike` yazılırsa fonksiyon, `str` dışında `pathlib.Path` gibi dosya yolu nesnelerini de kabul ettiğini belirtir.
- Sözlük tipleri, anahtar ve değer tipleriyle birlikte yazılır: `dict[str, Decimal]`.
- Fonksiyon içinde boş bir sözlük tanımlarken tipi belirtilir, çünkü `mypy` boş bir sözlüğün içine ne gireceğini tahmin edemez: `revenue: dict[str, Decimal] = {}`. `{}` boş sözlük tanımlamanın kısa yoludur.
- Değerleri `Decimal` olan bir sözlükte, başlangıç değeri de `Decimal` olmalıdır: `revenue.get(sku, Decimal("0"))`.

---

## 22 Aralık: Sorular

**Soru 1:** `revenue.get(sale.stock_code, Decimal("0"))` satırında neden `Decimal("0")` kullanıldı, neden sadece `0` yazılmadı?

`get(key, varsayılan)` metodu, anahtar sözlükte varsa değerini, yoksa verilen varsayılan değeri döndürür. Varsayılan değer verilmezse `None` döner ve `None + Decimal` işlemi `TypeError` hatası verir. Varsayılan değerin asıl sebebi budur. Sözlükte henüz yer almayan bir SKU'nun toplamı böylece 0'dan başlar.

`0` yerine `Decimal("0")` yazılmasının sebebi tip tutarlılığıdır. Sözlük `dict[str, Decimal]` olarak tanımlı ve `mypy` de bunu bekler. `0` yazılsa da Python toplamayı yapar, program çökmez. `Decimal` değerleri her zaman tırnak içinde yazılır: `Decimal(0.1)` float hatasını da içine taşır, `Decimal("0.1")` ise tam değeri saklar.

**Soru 2:** Bir döngüde sonuçları biriktirirken neden `sales = [parse_row(row)]` ya da `revenue.update({...})` gibi atamalar yanlış sonuç verir? Doğru biriktirme kalıbı nedir? (Bu hatayı 3 kez yaptım: `update`, `main` içindeki `sale` değişkeni ve `load_sales`.)

`sales = [parse_row(row)]` her turda listeyi yeni ve tek elemanlı bir listeyle değiştirir, döngü bitince elde sadece son satır kalır. `revenue.update({'stock_code': ..., 'endorsement': ...})` her turda aynı iki sabit anahtarın üzerine yazar. Doğru kalıplar şunlardır:

- Liste için: `sales.append(parse_row(row))`
- Sözlük için: `revenue[sku] = revenue.get(sku, 0) + değer`

---

## 22–24 Aralık: Pratik soruları

**Soru 3: Çıktı tahmini**

```python
totals = {}
for sku, amount in [("A", 2), ("B", 3), ("A", 5)]:
    totals = {sku: amount}
print(totals)
```

- İlk cevabım: `{"A": 5, "B": 3}` (yanlış)
- **Doğrusu:** `{'A': 5}`. `totals = {...}` ataması her turda sözlüğün tamamını yeni ve tek elemanlı bir sözlükle değiştirir, bu yüzden `B` de kaybolur.
- İlk düzeltme denemem: `totals = totals.get(sku, 0) + totals[sku]` (yanlış). Sol taraf `totals` olduğu için sözlüğün yerine bir sayı atanır. Sağ taraftaki `totals[sku]` ise henüz olmayan bir anahtar için `KeyError` verir.
- **Doğru düzeltme:** `totals[sku] = totals.get(sku, 0) + amount` → `{'A': 7, 'B': 3}`

**Soru 4: Hata ayıklama**

```python
def load(path):
    with open(path) as f:
        reader = csv.DictReader(f)
    return [row for row in reader]
```

- Çalışmaz. Hata: `ValueError: I/O operation on closed file`.
- Sebep: `DictReader` oluşturulduğu anda dosyadan bir şey okumaz, satırları döngü sırasında okur. Döngü `with` bloğunun dışında olduğu için okuma başladığında dosya kapanmış olur.
- Düzeltme: Döngüyü `with` bloğunun içine al. En kısa yol, `return` satırını bir girinti içeri almaktır.

**Soru 5: Senaryo.** CSV'deki `Quantity` sütununun adı `Qty` olarak değişirse ne olur?

- **`except Exception` kullanılırsa:** Program çökmez. Her satır için içinde sadece `'Quantity'` yazan bir uyarı loglanır, sonuç boş döner. Kod hatası, veri hatası gibi gizlenir.
- **`except ValidationError` kullanılırsa:** Program `KeyError: 'Quantity'` hatasıyla çöker. İlk cevabımda "ValidationError döner" demiştim, bu yanlış.
- **Neden:** Hata, model oluşmadan önce `row["Quantity"]` satırında, sözlükte anahtar bulunamadığı için oluşur. Bu bir `KeyError`'dır. `pydantic` henüz devreye girmediği için ortada `ValidationError` yoktur. `except` yalnızca hangi hatanın yakalanacağını seçer, hatanın türünü değiştirmez.
- **Hangisi daha iyi:** `except ValidationError`. Yapı hatası gizlenmez, program hemen çöker ve sorunu gösterir.

---

## 23 Aralık: Ne öğrendim?

1. **Döngüde biriktirme:** Döngüdeki `x = ...` ataması, `x`'in değerini her turda baştan değiştirir. Biriktirmek için sözlükte anahtarın değeri güncellenir:

   ```python
   for k, v in veri:
       d[k] = d.get(k, 0) + v
   ```

   Listeye eleman eklemek için `liste.append(...)` kullanılır. Dün öğrendiğimi sandığım bu konuda bugün yine hata yaptım, ama artık daha kalıcı oturduğunu hissediyorum. `["elma", "armut", "elma", "kiraz", "elma"]` sayma alıştırmasını ilk denemede doğru yazdım.

2. **`d[k]` ile `d.get(k, 0)` farkı:** Anahtar sözlükte yoksa `d[k]` ifadesi `KeyError` verir. `d.get(k, 0)` ise hata vermez, verilen varsayılan değeri (0) döndürür. SQL'deki `NVL(değer, alternatif)` / `ISNULL` yapısına benzer.

3. **`DictReader` dosyayı geç okur:** `csv.DictReader` ile bir değişken oluşturulduğunda dosyadan hiçbir satır okunmaz. Satırlar `for` döngüsü sırasında okunur. Döngü `with` bloğunun dışındaysa dosya çoktan kapanmıştır ve `ValueError: I/O operation on closed file` hatası alınır.

4. **`KeyError` ile `ValidationError` farkı:** Veri kaynağında olmayan bir sütun adından kaynaklanan hata, model oluşmadan önce `row['Quantity']` satırında `KeyError` olarak ortaya çıkar. `ValidationError` ise yalnızca bir değer modelde tanımlanan tipe uymadığında oluşur. `except ValidationError` bloğu `KeyError`'ı yakalamaz, program çöker. Böylece yapı hatası gizlenmemiş olur.

5. **Çalışma yöntemi:** Tahmin et → çalıştır → karşılaştır.

---

## 27 Aralık

**Soru:** `pytest` çıktısında başarısız bir testin adını ve hangi satırda hata verdiğini nerede görürsün?

- İlk cevabım: "Terminalde görürüz" (belirsiz).
- **Doğrusu:** Başarısız her testin hata bloğunun başlığında testin adı yazar: `___ test_cancellation_offsets_sale ___`. Hatanın oluştuğu satır `>` işaretiyle gösterilir, altında da dosya ve satır numarası yazar: `tests\test_main.py:36`. En alttaki özet satırı da şunu gösterir: `FAILED tests/test_main.py::test_adı`. Değişiklik yapmadan önce o satıra gidilir.

**Soru:** 23843 SKU'su brüt hesapta neden ilk 10'a girdi, net hesapta neden çıktı?

- **Kısa cevap:** 23843'te tek bir dev sipariş (80.995 adet) vardı ve hemen iptal edildi. Brüt hesapta `C` filtresi iptal kaydını hesaptan çıkardığı için sipariş satış olarak sayıldı. Net hesapta sipariş ile iptali birbirini götürdü ve toplam 0 oldu. İptaller örneklemden silinmedi, kodda filtrelendi.

**Soru:** Bir iş kararını değiştirdiğinde neden bazı testlerin başarısız olmasını beklersin?

- **Doğrusu:** Testler veri setini değil, verilen kararları ve kodun beklenen davranışını kayıt altına alır. Karar değişince eski davranışı kontrol eden test başarısız olur ve bilerek güncellenir. Asıl önemli durum şudur: Davranışı değiştirmek istemediğim halde bir test başarısız olursa, kodda bir hata var demektir.

**Not: En küçük ya da en büyük değeri bulmak**

Tek bir değer için sıralama yapmaya gerek yoktur. `min(d.items(), key=lambda x: x[1])` ve `max(...)` sonucu tek geçişte bulur. `sorted(...)[:1]` ise önce bütün listeyi sıralar, bu yüzden daha yavaştır.