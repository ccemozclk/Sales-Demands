**Akış 1 (Indexing):** `load_document` → `split_into_chunks` → `embed_texts` → `store_chunks`  
**Akış 2 (Query):** `soru`→ `search (içeride embed_texts)` → `list[tuple[Chunk, float]]`


| Modül | Girdi Tipi | Çıktı Tipi | Sorumluluk / Durum | Hata Olursa |
| --- | --- | --- | --- | --- |
| `load_document` | `str` | `str` | `data/KVKK_Metin.txt dizininde yer alan veriyi okur. str tipinde çıktı sunar.` | `Dosya yoksa Python kendisi FileNotFoundError verir. Dosya UTF-8 değilse UnicodeDecodeError verir. İki durumda da program çöker.`|
| `split_into_chunks` | `str` | `list[Chunk]` | `load_documentten gelen veriyi, alt parçalara-chunklara- ayrıştırmak. ` | `Metinde hiç "MADDE" bulunamazsa Python hata vermez, sadece boş bir liste döner. ` |
| `embed_texts` | `list[str]` | `list[list[float]]` | `split_into_chunks dan gelen ayrık veriyi, embed edip, sayısal matrislere dönüştürmek. ` | `ValidationError ile split_into_chunks dan gelen verideki yapısal hatayı yakalar, ilerlemeden programı çökertir.` |
| `store_chunks` | `list[Chunk] ve list[list[float]]` | `None` | `Embed edilen chunkları, Qdrant Db ye depolaması için bir pipeline.` | `` |
| `search` | `str` | `list[tuple[Chunk, float]]` | `Kullanıcı tarafından gönderilen sorguya chunklardaki uygun cevapları dönüş yapmak.` | `skorlar loglanır` |


**Chunk Modeli:** 

| Alan | Tip | Örnek | Neden | 
| --- | --- | --- | --- |
| `madde_no` | `str` | `"5", "Geçici 1" ` | `Geçici maddeler int tipine sığmaz` |
| `baslik` | `str` | `"Kişisel verilerin işlenme şartları"` | `Kullanıcının sorusu çoğu zaman başlıktaki kelimelerle örtüşür` |
| `bolum` | `str` | `"İKİNCİ BÖLÜM - Kişisel Verilerin İşlenmesi"` | `Sonuçlarda bağlam göstermek için` |
| `metin` | `str` | `Maddenin tamamı, fıkralarıyla birlikte` | `Embed edilecek ve kullanıcıya gösterilecek içerik` |


**Embed edilecek metini:** baslik + metin birleşimi.
