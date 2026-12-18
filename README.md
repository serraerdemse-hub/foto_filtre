# 📸 Mini Foto Filtre

Python ile sıfırdan yazılmış bir masaüstü **görüntü işleme** uygulaması.
Bir fotoğraf aç, filtre uygula, kendi damganı bas, histogramını incele ve kaydet.

<img width="736" height="597" alt="image" src="https://github.com/user-attachments/assets/91213c89-cdd8-4ffa-abda-8c51afb7b518" />

> **Temel fikir:** Bir fotoğraf aslında bir sayı ızgarasıdır. Her piksel üç sayıdan
> (Kırmızı, Yeşil, Mavi; her biri 0–255) oluşur. Filtre uygulamak = bu sayılarla hesap yapmak.

---

## ✨ Özellikler

| Kategori | Özellik | Nasıl çalışır? |
|---|---|---|
| 🎨 Renk | **Gri tonlama** | Ağırlıklı ortalama: `0.299·R + 0.587·G + 0.114·B` |
| | **Parlaklık + / −** | Her piksele sayı ekle/çıkar, taşmayı `np.clip` ile önle |
| | **Negatif** | Her değeri 255'ten çıkar |
| | **Eşikleme** | Gri değer ≥ 128 ise beyaz, değilse siyah (`np.where`) |
| | **Sepya** | Her yeni kanal, üç eski kanalın ağırlıklı toplamı |
| 🔍 Hazır filtreler | **Bulanık** | Pillow `GaussianBlur` |
| | **Kenar** | Pillow `FIND_EDGES` |
| | **Keskinleştir** | Pillow `SHARPEN` |
| 🔄 Geometri | **Döndür (90°)** | `np.rot90`: değer değil, piksellerin yeri değişir |
| | **Aynala** | `np.fliplr`: her satır ters çevrilir |
| ✍️ Damga | **Yarı saydam yazı** | Şeffaf katmana çiz, `alpha_composite` ile bindir |
| 🎚️ Canlı ayar | **Parlaklık kaydırıcısı** | Sürükledikçe sonuç anında güncellenir |
| 📊 Analiz | **Histogram** | Her kanalda 0–255 değerlerinin dağılımı (`np.bincount`), filtrelerle canlı güncellenir |
| 📁 Dosya | **Aç / Sıfırla / Kaydet** | Orijinal ayrı saklanır, tek tıkla geri dönülür |

---

## 🏗️ Mimari: Çekirdek ve Arayüz Ayrı

```
foto_filtre/
├── main.py                 # Giriş noktası (yalnızca arayüzü başlatır)
├── src/
│   ├── core/
│   │   └── islemler.py     # ÇEKİRDEK: saf filtre fonksiyonları (numpy → numpy)
│   └── gui/
│       └── uygulama.py     # ARAYÜZ: Tkinter penceresi, butonlar, olaylar
├── ornek/
│   └── manzara.png         # Açılışta yüklenen örnek fotoğraf
└── docs/
    └── ekran.png           # Ekran görüntüsü
```

- **Çekirdek** pencereyi bilmez: her filtre bir numpy dizisi alır, yeni bir dizi döndürür.
  Bu sayede tek başına test edilebilir.
- **Arayüz** filtrelerin nasıl çalıştığını bilmez: butona basılınca çekirdekteki fonksiyonu çağırır.
- Yeni bir filtre eklemek **iki adımdır**: `islemler.py`'ye fonksiyonu yaz, `uygulama.py`'ye bir buton ekle.

---

## 🚀 Kurulum ve Çalıştırma

**Gereksinimler:** Python 3.10+ (Tkinter Python ile birlikte gelir)

```bash
pip install pillow numpy
python main.py
```

---

## 🧪 Denemek İçin

1. **Sepya**'ya bas, ardından **Damga Ekle** ile adını fotoğrafa yaz.
2. **Histogram**'ı aç ve pencere açıkken **Negatif**'e bas: grafik ters döner.
3. **Parlaklık** kaydırıcısını sürükle: hem fotoğraf hem histogram canlı değişir.
4. **Eşikle**'ye bas: histogramda yalnızca iki uç (0 ve 255) kalır.
5. **Sıfırla** ile orijinale dön, **Kaydet** ile sonucu dosyaya yaz.

---

## 🛠️ Kullanılan Teknolojiler

- **Python 3**
- **numpy**: piksel ızgarası üzerinde hızlı hesap
- **Pillow (PIL)**: dosya açma/kaydetme, hazır filtreler, damga çizimi
- **Tkinter**: masaüstü arayüzü ve olay döngüsü

---

Kayseri Üniversitesi · Yazılım Mühendisliği · Python ile Programlama Atölyesi
