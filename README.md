# Python ile PPM Formatında Görsel Üretici (Pixel Art Generator)

Bu proje, Python'un dosya yazma yeteneğini kullanarak kullanıcının seçtiği desene, boyutlara ve RGB renk değerlerine göre metin tabanlı .ppm (Portable Pixmap) formatında görüntü dosyaları oluşturan bir uygulamadır.

## Öğrenci Bilgileri

- **Ad Soyad:** Funda ÇAKAN
- **Öğrenci Numarası:** 25360859081
- **Grup / Konu:** 2. Grup — Görsel Veri Temsili ve Piksel Sanatı (RGB & Bitmap)

## Proje Konusu

**Python ile PPM Formatında Görsel Üretici (Pixel Art Generator)** — Kullanıcının seçimine göre satranç tahtası, çizgili desen veya iki renk arası gradyan geçiş içeren .ppm formatında piksel sanatı görselleri üreten Python uygulaması.

## Kurulum ve Çalıştırma

### Gereksinimler

- **Python Sürümü:** Python 3.x (standart kütüphane yeterlidir; harici paket kurulumu gerektirmez).

 Not: Oluşan .ppm dosyalarını doğrudan VS Code içinde önizlemek isterseniz VS Code'a uygun bir PPM görüntüleyici eklentisi kurabilir veya dosyayı harici bir görsel görüntüleyiciyle açabilirsiniz.
- **Önerilen Repo Yapısı:**

```text
├── src/
│   └── RGB_and_Bitmap.py          # Python kodu
├── sunum.pdf                      # Sunum
└── README.md                      # Proje dokümantasyonu
```

### Çalıştırma Adımları

1. Depoyu bilgisayarınıza indirin veya klonlayın:
   ```bash
   git clone <https://github.com/Funda-cakan/BMG-donem-projesi---Pixel-Art-Generator-.git>
   cd <BMG-donem-projesi---Pixel-Art-Generator->
   ```
2. Kaynak kodun bulunduğu dizine geçin ve programı çalıştırın:
   ```bash
   python src/RGB_and_Bitmap.py
   ```
3. Terminal menüsünden '1', '2' veya '3' seçeneğini girip istenen piksel/renk değerlerini girdikten sonra oluşan .ppm dosyasını standart bir görsel görüntüleyici ile açabilirsiniz. Çıkmak için 0 tuşlayabilirsiniz.

## Proje ve Algoritma Açıklaması

### Genel Mimari

Program, modüler fonksiyonlar üzerine kuruludur:
- **Girdi ve Doğrulama (renk_sec):** Her RGB kanalı (kırmızı, yeşil, mavi) için 0–255 aralığında geçerli bir tam sayı girilene kadar döngüyle kullanıcıdan değer alır ve '(r, g, b)' demeti döndürür.
- **Dosya Yazma (ppm_kaydet):** Piksel matrisinden genişlik ve yükseklik bilgisini alır; UTF-8 metin modunda açılan `.ppm` dosyasına `P3`, `genişlik yükseklik`, `255` başlık satırlarını ve ardından her satırdaki piksellerin 'r g b' değerlerini yazar.
- **Desen Üreticiler (satrancTahtasi, cizgiliDesen, gradyanGecis):** Seçilen desene göre `pikseller` matrisini (satır listeleri içinde `(r, g, b)` üçlüleri) oluşturup `ppm_kaydet` fonksiyonuna aktarır.
- **Menü ve Akış Kontrolü (main):** Sonsuz döngü içinde kullanıcıya desen seçeneklerini sunar, parametreleri toplar, ilgili desen fonksiyonunu çağırır veya `0` ile programdan çıkar.

### Algoritmalar ve Çalışma Mantığı

1. **Satranç Tahtası Deseni (`satrancTahtasi`):**
   - `kutu_sayisi`, `boyut`, `renk1` ve `renk2` parametrelerini alır.
   - Satır (`i`) ve sütun (`j`) indekslerinin toplamının çift veya tek olmasına (`(i + j) % 2 == 0`) göre `renk1` ile `renk2` arasında geçiş yapar ve her kareyi `boyut` kadar genişletip satır listesine ekler.

2. **Çizgili Desen (`cizgiliDesen`):**
   - `kalinlik`, `genislik`, `yukseklik` ve `tekrar` değerlerini `max(1, int(...))` ile en az `1` olacak şekilde sınırlar; `yon` parametresini `strip().lower()` ile eşitler.
   - Kullanıcıdan 3 renk (`renk1`, `renk2`, `renk3`) alır.
   - `yon == "y"` (Yatay) durumunda her tekrar ve renk için `genislik` uzunluğunda satırları `kalinlik` kez ekler.
   - `yon == "d"` (Dikey) durumunda her renk için `kalinlik` kadar yatay genişlik ekleyerek tek bir satır oluşturur ve bunu `yukseklik` kez tekrarlar.

3. **İki Renk Arası Gradyan Geçiş (`gradyanGecis`):**
   - `adim_sayisi` değerini en az `2`, `yukseklik` ve `blok_genisligi` değerlerini en az `1` olarak alır.
   - Başlangıç (`renk1`) ve bitiş (`renk2`) RGB renkleri arasında geçişi uygular:
     - `t = i / (adim_sayisi - 1)` oranıyla her `i` adımı için ara `(r, g, b)` değerlerini hesaplar.
   - `yon == "d"` ise her ara rengi `blok_genisligi` kadar yan yana dizip `yukseklik` satır boyunca yazar; `yon == "y"` ise her ara rengi `adim_sayisi * blok_genisligi` genişliğinde yatay şeritler halinde `yukseklik` satır boyunca yazar.
