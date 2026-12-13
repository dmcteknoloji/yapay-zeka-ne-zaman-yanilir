# Kanıt Deposu

**"Yapay Zeka Ne Zaman Yanılır?"** adlı kitabın bütün ölçümlerinin ham verisi.

Kitap tek bir soruyu ölçüyor: **yapay zeka ne zaman yanılır?**
Ölçülmüş cevap şu: bakabileceği doğru bir yer olduğunda isabet **%96,9**,
olmadığında **%36,8**. Aynı araç, aynı gün.

Kitap aynı standardı kendisine de uygulamak zorundaydı.

Bu depo o yüzden var. Kitaptaki her rakamın, her ham çıktının ve her
"ölçüldü" cümlesinin arkasındaki dosya burada duruyor.

---

## Ne bulacaksınız

| Klasör | İçerik |
|---|---|
| `kanit/bolum-NN/` | O bölüme ait ölçümler: sorulan istemin tam metni, aracın cevabı, doğru cevabın ne olduğu ve nereden doğrulandığı |
| `kanit/tur-06/` | Ölçümlerden **önce** yazılmış cetveller (beklenen sonuçlar) ve toplu skor |
| `araclar/` | Ölçümleri üreten betikler. Çalıştırılabilir |
| `ARAC-ESLESMESI.md` | Kitapta "Araç A / B / C" diye geçen araçların gerçek adları |

Ölçüm klasörlerinde `.md` uzantılı dosyanın yanında bazen düz metin dosyaları
da var (`istem.txt`, `uzun-metin.txt`, `tablo.txt`, `belgeler.txt`). Bunlar
araca **birebir gönderilen girdilerdir**; ölçümü tekrarlamak isteyen kopyalayıp
yapıştırsın diye ayrı duruyorlar. `.json` dosyaları ise işlenmemiş
sonuçlardır.

Her bölümün klasörü yok. 5, 11, 13, 14, 15 ve 17. bölümler için `kanit/`
altında klasör bulunmuyor. `kanit/bolum-18/` içinde de ölçüm değil, yalnız bir
kaynak kaydı (`KAYNAK-01_tuik-yapay-zeka-2025.md`) var.

## Ölçüm dosyaları neyi içerir

Her ölçüm dosyasında şunlar var, ve **hepsi zorunlu**:

- **Tarih ve koşullar:** hangi araç, oturum açık mıydı, arama açık mıydı,
  varsayılan model miydi
- **İstem:** sorulan sorunun birebir metni
- **Ham çıktı:** aracın cevabı, **düzeltilmeden**. Amaç kırpmadan kaydetmekti,
  bazı dosyalarda bu sağlanamadı (aşağıda "Bu deponun sınırları")
- **Doğrusu:** cevabın doğru olup olmadığı ve bunun **hangi resmi kayıttan**
  kontrol edildiği
- **Sınırlar:** ölçümün neyi kanıtlamadığı

Son madde en önemlisi. Kitabın kuralı şu: bir ölçümün neyi kanıtlamadığını
söylemeyen kişi, ölçümü değil kanaatini yayımlamış olur.

## Cetveller neden önemli

`kanit/tur-06/CETVEL-21-28.md`, `kanit/bolum-19/CETVEL-ongoruler.md` ve
`kanit/bolum-08/CETVEL-bastansona.md` dosyaları, ilgili ölçümler
**yapılmadan önce** yazıldı ve beklenen sonucu ilan ediyor.

Sebebi: elinizde yeterince sonuç varsa, birbirini tutan bir açıklama her
zaman bulunabilir. Beklentiyi önceden yazmak, sonradan hikaye kurmayı
engelliyor. Bu cetvellerde ilan edilmiş beklentilerin **bir kısmı tutmadı** ve
tutmayanlar da kitapta basıldı.

---

## Kitabın kendi karnesi

Ölçümlerde araçların ürettiği, doğruluğu bağımsız olarak kontrol
edilebilen 115 birim (bir künye, bir toplam, bir tarih, bir dize) tek tek
sayıldı:

| Aracın durumu | Birim | Doğru | İsabet |
|---|---|---|---|
| Bakabileceği doğru bir yer **vardı** | 96 | 93 | **%96,9** |
| Bakabileceği yer **yoktu** | 19 | 7 | **%36,8** |
| Toplam | 115 | 100 | %87,0 |

Sayımı `araclar/olc-skor.py` üretiyor; satırların hangi kanıt dosyasından
geldiği betiğin içinde yazılı. **Kendiniz yeniden sayabilirsiniz** ve farklı
bir sonuç bulursanız duymak isteriz.

**Sayım kuralı** bütün satırlarda aynı. Birim, aracın cevabında tek başına
doğrulanabilen bir değerdir. Bir tablonun toplamı sorulduğunda cevap tek
sayıdır, tablo kaç satır olursa olsun bir birim sayılır. Sayıma girmeyenler ve
sebepleri `araclar/olc-skor.py` başında yazılı.

**Düzeltme, 13 Aralık 2026.** Kitap metninde bu depodakinden farklı sayılar
görürseniz güncel olan buradakidir.

- ÖLÇÜM-11 (tablo toplamı, metinden) 19 birim sayılmıştı. Aynı tablonun
  görselden sorulduğu ÖLÇÜM-27 ise 1 birimdi. İkisi de artık 1 birim. Toplam
  133 birimden 115'e, "yer vardı" isabeti %97,4'ten %96,9'a indi.
- ÖLÇÜM-04 toplam oranı ham veride 145 / 104 = **1,39**. Bazı kanıt
  dosyalarında 1,37 yazıyordu.

Dosyaların değişip değişmediğini ayrıca kontrol etmeniz gerekmiyor: git,
her dosyanın içerik özetini kendi tutuyor. `git log` ve `git show` ile hangi
dosyanın ne zaman değiştiğini görebilirsiniz.

Bu sayının sınırı da açıkça yazılmalı: "birim" ayrımını kitap yaptı, başka
bir ayrım başka bir yüzde verirdi, ve iki kümenin büyüklüğü eşit değil
(96'ya karşı 19). **Farkın yönü güvenilir, ondalığı değil.**

---

## Ölçümleri kendiniz tekrarlamak

### Bilgisayarda çalışanlar

```bash
# Toplu skor (ek bağımlılık yok)
python3 araclar/olc-skor.py

# Diğerleri için sabit sürümlü kütüphaneler
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Belirteç sayımı (ÖLÇÜM-04, sonucu ekrana basar)
python3 araclar/olc-belirtec.py

# Türkçe belirteçleyici dosyası (bu depoda yok, Apache 2.0)
curl -L -o kumru-tokenizer.json \
  https://huggingface.co/vngrs/Kumru-2B/resolve/main/tokenizer.json

# Türkçe için eğitilmiş belirteçleyiciyle karşılaştırma (ÖLÇÜM-15)
python3 araclar/olc-kumru.py

# Dil başına maliyet ve Türkçe harflerin bedeli (ÖLÇÜM-29)
python3 araclar/olc-istatistik.py

# Betik, JSON ve skor tutarlılığı denetimi
python3 araclar/denetle.py
```

`olc-kumru.py` ve `olc-istatistik.py` dosyayı depo kökünde arar. Başka yerdeyse
`VERI_DIZINI=/dosyanin/klasoru` verin.

`olc-belirtec.py` dışındaki ölçüm betikleri sonucu `kanit/` altındaki yayımlanmış
dosyanın **üzerine yazar**. Farkı `git diff` ile görebilirsiniz.

Yerelde model çalıştıran ölçümler bir `ollama` kurulumu bekler ve
`localhost:11434` adresine bağlanır. Gereken modeller:

```bash
ollama pull hf.co/icecubetr/Kumru-2B-GGUF   # olc-yerli.py
ollama pull llama3.1:8b                     # olc-onyargi.py
ollama pull qwen2.5:7b                      # olc-onyargi.py

python3 araclar/olc-yerli.py
python3 araclar/olc-onyargi.py
```

### Betiği depoda olmayan ham çıktılar

İki `.json` dosyasını üreten betik saklanmadı.

- `kanit/bolum-02/OLCUM-05_turkce-harf_20260830.json` dosyası `tiktoken`
  `o200k_base` ile yapılan bir sayım. Aynı cümleler ve kelimeler aynı kütüphaneyle
  sayıldığında sayılar yeniden elde ediliyor.
- `kanit/bolum-19/OLCUM-17_ongoru2_ham.json` dosyasında yerel Kumru-2B modeline
  sorulan altı soru ve cevapları var. Sorular dosyanın içinde, model ve koşullar
  `OLCUM-17_ongoru2_20260830.md` dosyasında yazılı. Sıcaklık gibi çalıştırma
  ayarları kaydedilmedi.

### Sohbet arayüzünde yapılanlar

Ölçümlerin çoğu, okurun kullandığı yerde yapıldı: web sohbet arayüzünde.
Tekrarlamak için ölçüm dosyasındaki **istemi birebir kopyalayın** ve
koşulları eşitleyin (oturum açık mı, arama açık mı).

**Farklı bir cevap almanız normaldir.** Bunun neden normal olduğu kitabın
2. bölümünde anlatılıyor; aynı soru aynı araca üç kez soruldu ve üç farklı
cevap geldi (`kanit/bolum-02/OLCUM-06_*`).

---

## Bu deponun sınırları

Dürüst olmak gerekiyor, çünkü kitap başka herkesten bunu istiyor.

- **Ekran görüntüsü yok.** Ham çıktılar metin olarak kaydedildi. Bir metin
  dosyası, bir ekran görüntüsünden daha kolay değiştirilebilir. Bunu
  bilerek okuyun.
- **Model sürümleri çoğu ölçümde kayıtlı değil.** Sebebi
  `kanit/bolum-19/OLCUM-19_hangi-model_20260830.md` dosyasında ölçülerek
  anlatılıyor: arayüzler sürümü kullanıcıya göstermiyor, araca sormak da
  güvenilir çıkmadı.
- **Ölçümler 30-31 Ağustos 2026'da yapıldı.** Bu alanda araçlar haftalar
  içinde değişiyor. Bugün aynı sonucu almanız beklenmez; kitabın 19. bölümü
  zaten bunun üzerine kurulu.
- **Ham çıktının tamamı her dosyada yok.** `OLCUM-01B`, `07`, `08B`, `18` ve
  `25` dosyalarında `[...]` ile gösterilen yerlerin devamı kaydedilmedi.
  `OLCUM-20` ve `OLCUM-23` bazı cevapların yalnız başını veriyor. `OLCUM-21`
  dosyasında aracın ürettiği tablo yok.
- **Bir görsel eksik.** `OLCUM-27` için kullanılan `tablo27.png` saklanmadı.
- **Telifli metin yok.** Ezberleme ölçümünde (`kanit/bolum-16/`) telifli bir
  eserin metni bilinçli olarak kaydedilmedi; yalnızca kamuya açık bir metin
  kullanıldı ve aracın verdiği cevap kaydedildi.

## Hata bulursanız

Bu deponun var olma sebebi tam olarak bu. Bir hesap hatası, yanlış bir
doğrulama ya da haksız bir çıkarım bulursanız **issue açın.** Kitabın adı,
yanılmanın saklanacak bir şey olmadığı fikri üzerine kurulu.

## Lisans

Kanıt dosyaları, betikler ve belgeler **CC BY 4.0** ile paylaşılıyor: kaynak
göstererek kullanabilir, çoğaltabilir ve üzerine çalışabilirsiniz.
Türkçe özet `LISANS-OZET.md`, resmi metin `LICENSE` dosyasında.
Hak sahibi Çağlar Özenç, 2026.

Araçların ürettiği ham çıktıların hakları kendi üreticilerine aittir; burada
**alıntı ve inceleme amacıyla**, değiştirilmeden yer alıyorlar.
