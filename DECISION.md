* Neden except Exception değil de except ValidationError kullandık?:

    - ValidationError kullanmamızın sebebi, program yazarken- programlama yaparken, veriden kaynaklı bir hata olduğunda bu hatanın, yakalanması ve hangi satırda hata var ise bunu logging ile kullanıcya söylemesidir. Eğer programda yani kodda bir hata var ise, program çöker bu da hatayı doğru yakalayıp çözmemize olanak sağlar. Exception yazsaydık kod hataları da yakalanır ve veri hatası gibi gizlenirdi; ValidationError yalnızca veri hatalarını yakalar.

* Optional[str] neden boş değeri None'a çevirmedi?

    - '' Karakteri geçerli bir string ifade olarak geçer. Ancak, Optional[str] = None yapmak, bu alan None olabilir anlamına gelmektedir. = None denildiğinde, eğer obje tanımlanırken ilgili alan için hiç bir değer girilmez ise None değeri dönecektir. '' Karakteri eğer, obje tanımlanırken ilgili str alanına verilirse hiç değiştirilmeden kalır ama ilgili objede str alana hiç değer verilmez ise None olarak kabul görür. Bu durumda, bir str değeri modele vermeden önce '' or None yaparız. 

* update kullanımı neden yanlıştı? get(sku, 0) ne yapıyor?

    - Sorun update() metodunda değildi; sorun kullanılan key,value çiftindeki key ataması idi. Burada, sabit bir stock_code değeri ataması kullanıldığı için sürekli aynı stock_code için,
    güncelleme yapılıp duruldu. Ancak, get() metodu ile, sözlükte yer alan her bir sku ve sku karşısında ilgili toplam alınabilirdi. Böylece, for döngüsünde her bir stock_code okundu ve karşısına ilgili hesaplama sonucu döndürüldü. Eğer bir stock_code sözlük içinde yer almıyorsa, toplam 0'dan başlar ve satırın cirosu eklenir. Update işlemi ise "revenue[sku] = ..."
    işleminde yapıldı. Yani, X keyinde yer alan bir skunun revenue değeri her defasında "revenue[sku] = ..." ile güncellendi. 

* Parayla çalışırken neden float değil de Decimal kullanıyoruz?

    - Çünkü float tipi, sayıları ikili sistemde 0.1, 0.6 gibi ve bazı ondalık sayılar ikili sistemde tam olarak ifade edilemez; bazı değerlerde görülen 15.1000005 gibi değerler bu hatanın göstergesi. Bu hata da her toplamada kümülatif olarak artarak daha da hatalı olmaya devam eder. Ama decimal tipi, sayıları 10 tabanında sakladığı için ondalık sayılar tam olarak tutulup bu sayılara bağlı işlemler de daha az sorun ile çözülür. 

* Brüt satışı neden seçtin? Hangi soruya cevap arasaydın net satışı seçerdin?

    - Net satışı seçmemiz için ne kazandık? sorusuna yanıt aramamız lazım olurdu. Çünkü SKU kodlarında yer alan iptal faturalarının(C ile başlayanlar) orjinal satış faturaları  olmadığı için  negatif değerler elde ediliyordu bundan dolayı brüt satış tercih edildi. Bu durumda kod bazında net satışı hesaplamak doğru olmayacaktı. Kırılımdan bağımsız olarak, müşteri bazında da sku bazında da gelen talebi hesaplamak için brüt satışı hesaplamak daha doğru sonuç verecekti. 

    - Bu mantık, büyük veride işe yaramadığı için, net satışa dönüldü. 

