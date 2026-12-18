# # Mini Foto Filtre

Python, Pillow, numpy ve Tkinter ile yazılmış bir masaüstü fotoğraf filtre uygulaması.

## Özellikler
- Filtreler: gri, parlaklık (+/−), negatif, eşikleme, sepya, bulanık, kenar, keskinleştir
- Geometri: 90° döndür, yatay aynala
- Yarı saydam metin damgası
- Canlı parlaklık kaydırıcısı
- Canlı R-G-B histogram penceresi
- Fotoğraf aç / sıfırla / kaydet

## Mimari
- `src/core/islemler.py`: çekirdek, saf filtre fonksiyonları (numpy dizisi alır, numpy dizisi döndürür)
- `src/gui/uygulama.py`: Tkinter arayüzü
- `main.py`: giriş noktası

## Kurulum ve çalıştırma
    pip install pillow numpy
    python main.py
