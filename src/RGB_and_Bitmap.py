# Funda ÇAKAN 
# 25360859081
# Bilgisayar Mühendisliği
# Bilgisayar Öühendisliğine Giriş Dönem Projesi
# Bursa Teknik Üniversitesi

#================================================================
# -------RENK FONKSİYONU-------
# Renk tonlarını ayarlamak için tasarladığımız fonksiyon.
# Burayı bir döngü içerisinde verdim çünkü olası aralık dışı bir yazımda program hata vermek yerine tekrar sorsun ve kod sorunsuz devam etsin.
def renk_sec(renk_adi="Renk"):
    print(f"\n--- {renk_adi} ---")
    degerler = []

    for kanal in ("kırmızı", "yeşil", "mavi"):
        while True:
            deger = int(input(f"0-255 aralığında bir {kanal} değeri girin: "))
            if 0 <= deger <= 255:
                degerler.append(deger)
                break
            print("Hata! Değer 0 ile 255 arasında olmalıdır.")

    return tuple(degerler)
#================================================================
# -------PPM FORMATINA DÖNÜŞTÜRME FONKSİYONU-------
# with open kısmı metin tabanlı resim formatıdır
# yazdırma modudur.
# encoding="utf-8" verilen sembolleri sayısal değere dönüştürür.
# f, with bloğu içerisinde bizim kullandığımız bir tanımlayıcıdır.
# P3, Renklerin dosyaya okunabilir metin (ASCII sayı) olarak yazıldığını gösterir.
def ppm_kaydet(dosya_adi, pikseller):
    yukseklik = len(pikseller)
    genislik = len(pikseller[0]) if yukseklik > 0 else 0

    with open(dosya_adi, "w", encoding="utf-8") as f:
        f.write("P3\n")
        f.write(f"{genislik} {yukseklik}\n")
        f.write("255\n")

        for satir in pikseller:
            f.write(" ".join(f"{r} {g} {b}" for r, g, b in satir) + "\n")

    print(f"Resim '{dosya_adi}' olarak kaydedildi.")
#================================================================
# -------SATRANC TAHTASI FONKSİYONU-------
# Satranç tahtası deseni oluşturmak için tasarladığım fonksiyon. main fonksiyonda girilen değerler burada işlenir.
# Sonda bir dosya_adı parametresi var burası oluşturulan görseli .ppm formatında kaydeder.
# Ternary ifade satır-sütun sayısı toplamı tek olanları 1. renk çift olanları 2. renk yapmamızı sağlar. 
# j ler sütun bilgisini tutar ve o satırdaki tüm sütün bilgileri de satir listesinde geçici tutulur ki karışıklık olmasın.
# pikseller, resmin satır satır piksel renklerini tutan listedir. İçinde her piksel (r, g, b) üçlüsü olarak durur.
# Tüm işlemler bittiğinde en sonda ppm formatında bir dosya oluşturmak için ppm_kaydet fonksiyonuna gönderir.
def satrancTahtasi(kutu_sayisi, boyut, renk1, renk2, dosya_adi="satranc_tahtası.ppm"):
    pikseller=[]

    for i in range(kutu_sayisi):
        for x in range(boyut):  
            satir = []  
            for j in range(kutu_sayisi):
                aktif_renk = renk1 if (i + j) % 2 == 0 else renk2
                satir.extend([aktif_renk] * boyut)
            pikseller.append(satir)
            
    ppm_kaydet(dosya_adi, pikseller)
#================================================================
# Çizgili Desen Fonksiyonu
# max(1,...) kullanıldı çünkü olası bir girilen negatif sayıda sistem, hata vermek yerine 1 değerine göre sonuç verecek.
# .lower() kullanıldı. Girilen harfi küçültür bu durumda büyük küçük harf farkını ortadan kaldırır.
def cizgiliDesen(yon, kalinlik, genislik, yukseklik, tekrar, dosya_adi="cizgili_desen.ppm"):
    kalinlik = max(1, int(kalinlik))
    genislik = max(1, int(genislik))
    yukseklik = max(1, int(yukseklik))
    tekrar = max(1, int(tekrar))
    yon = yon.strip().lower()

    renk1 = renk_sec("1. Renk")
    renk2 = renk_sec("2. Renk")
    renk3 = renk_sec("3. Renk")
    renkler = [renk1, renk2, renk3]
    pikseller = []

    if yon == "y":
        for x in range(tekrar):
            for rgb in renkler:
                satir = [rgb] * genislik
                for i in range(kalinlik):
                    pikseller.append(satir)
    elif yon == "d":
        satir = []
        for x in range(tekrar):
            for rgb in renkler:
                satir.extend([rgb] * kalinlik)
        for i in range(yukseklik):
            pikseller.append(satir)
    else:
        print("Geçersiz yön! Lütfen Y (Yatay) veya D (Dikey) girin.")
        return

    ppm_kaydet(dosya_adi, pikseller)
#================================================================
# -------Gradyan Geçiş için-------
def gradyanGecis(yon, adim_sayisi, yukseklik, blok_genisligi, dosya_adi="gradyan_gecis.ppm"):
    yon = yon.strip().lower()
    adim_sayisi = max(2, int(adim_sayisi))
    yukseklik = max(1, int(yukseklik))
    blok_genisligi = max(1, int(blok_genisligi))

    renk1 = renk_sec("Başlangıç Rengi")
    renk2 = renk_sec("Bitiş Rengi")
    r1, g1, b1 = renk1
    r2, g2, b2 = renk2

    # Her adımdaki ara RGB renklerini hesaplanıyor.
    ara_renkler = []
    for i in range(adim_sayisi):
        t = i / (adim_sayisi - 1)
        r = int(r1 + (r2 - r1) * t)
        g = int(g1 + (g2 - g1) * t)
        b = int(b1 + (b2 - b1) * t)
        ara_renkler.append((r, g, b))

    pikseller = []
    if yon == "d":
        satir = []
        for rgb in ara_renkler:
            satir.extend([rgb] * blok_genisligi)
        for _ in range(yukseklik):
            pikseller.append(satir)
    elif yon == "y":
        satir_genisligi = adim_sayisi * blok_genisligi
        for rgb in ara_renkler:
            satir = [rgb] * satir_genisligi
            for _ in range(yukseklik):
                pikseller.append(satir)
    else:
        print("Geçersiz yön! Lütfen Y (Yatay) veya D (Dikey) girin.")
        return

    ppm_kaydet(dosya_adi, pikseller)
#================================================================
# -------ANA FONKSİYON-------
# Bir döngü içerisinde veriyoruz ki programı tekrar tekrar çalıştırabilelim        
# Program döngü içinde olduğundan bitirmek için bir koşul koymalıyız.
def main():                          
    while (True):
        print("~~~~~~~ PPM PIXEL ART GENERATOR ~~~~~~~")            
        print("Aşağıda verilen desen çeşitlerinden birini seçiniz.")
        print("1. Satranç Tahtası Deseni.")
        print("2. Çizgili Desen.")
        print("3. İki Renk Arası Gradyan Geçiş.")

        # .strip() =>Kullanıcının verdiği cevapta başta veya sonda yanlışlıkla koyulmuş boşluk varsa onu yok eder ki seçimler doğru çalışsın.
        secim = input("Seçeneklerden birini seçiniz. \nEğer programdan çıkmak isterseniz 0 tuşlayınız.\n\n: ").strip()

        # 1. için kullanıcının girmesi gereken değerleri alıyoruz.
        if secim == "1":
            print("Satranç Tahtası Deseni seçildi.")
            kutu_sayisi = int(input("Oluşturmak istediğiniz satır/kutu sayısını giriniz: "))
            boyut = int(input("Kutuların boyutunu giriniz: "))
            renk1 = renk_sec("1. Renk")
            renk2 = renk_sec("2. Renk")
            satrancTahtasi(kutu_sayisi, boyut, renk1, renk2)

        # 2. için kullanıcının girmesi gereken değerleri alıyoruz.
        elif secim == "2":
            print("Çizgili Desen seçildi.")
            yon = input("Yön seçin (Y: Yatay, D: Dikey): ").strip()
            kalinlik = int(input("Çizgi kalınlığını giriniz (piksel): "))
            genislik = int(input("Genişliği giriniz (piksel): "))
            yukseklik = int(input("Yüksekliği giriniz (piksel): "))
            tekrar = int(input("Desen tekrar sayısını giriniz: "))
            cizgiliDesen(yon, kalinlik, genislik, yukseklik, tekrar)
        # 3. seçim için kullanıcının girmesi gereken değerleri alıyoruz.
        elif secim == "3":
            print("Gradyan Geçiş seçildi.")
            yon = input("Yön seçin (Y: Yatay, D: Dikey): ").strip()
            adim_sayisi = int(input("Geçiş adım sayısını girin (ör. 15): "))
            yukseklik = int(input("Yüksekliği giriniz (piksel): "))
            blok_genisligi = int(input("Her adımın blok genişliğini giriniz (piksel): "))
            gradyanGecis(yon, adim_sayisi, yukseklik, blok_genisligi)
            
        elif secim == "0":
            print("Programdan Çıkılıyor...")
            break
        else:
            print("Seçiminiz tanımsızdır!! Lütfen başka bir tuşlama yapınız.")
            
if __name__ == "__main__":
    main()
            
        

