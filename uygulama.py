import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox

import numpy as np
from PIL import Image, ImageTk

from src.core import islemler as F

PROJE_KOKU = Path(__file__).resolve().parents[2]   # foto_filtre/
EKRAN_MAX = (800, 600)   # büyük fotoğraflar ekranda bu boyuta küçültülür


class Uygulama:
    """Pencereyi kurar ve uygulamanın durumunu (güncel görüntü) tutar."""

    def __init__(self, kok: tk.Tk) -> None:
        self.kok = kok
        kok.title("Mini Foto Filtre")

        # --- DURUM: üç kopya ---
        self.orijinal = None   # açılan fotoğraf, hiç değişmez
        self.dizi = None       # ekranda görünen (filtreli) hâl
        self.taban = None      # kaydırıcının üstüne bindiği son filtreli hâl
        self.tk_resim = None   # Tkinter resmi (referansı sakla!)

        # --- 1) Üst çubuk: dosya ve geometri ---
        self._buton_cubugu([
            ("Aç", self.ac),
            ("Sıfırla", self.sifirla),
            ("↻ Döndür", lambda: self.uygula(F.dondur)),
            ("⇄ Aynala", lambda: self.uygula(F.aynala)),
            ("Kaydet", self.kaydet),
        ])

        # --- 2) Resim alanı ---
        self.resim_etiketi = tk.Label(kok, bg="#222222")
        self.resim_etiketi.pack(padx=10, pady=6)

        # --- 3) Filtre butonları (iki satır) ---
        self._buton_cubugu([
            ("Gri", lambda: self.uygula(F.gri)),
            ("Parlak +", lambda: self.uygula(lambda d: F.parlaklik(d, 40))),
            ("Karart −", lambda: self.uygula(lambda d: F.parlaklik(d, -40))),
            ("Negatif", lambda: self.uygula(F.negatif)),
        ])
        self._buton_cubugu([
            ("Eşikle", lambda: self.uygula(lambda d: F.esik(d, 128))),
            ("Sepya", lambda: self.uygula(F.sepya)),
            ("Bulanık", lambda: self.uygula(lambda d: F.bulanik(d, 3))),
            ("Kenar", lambda: self.uygula(F.kenar)),
            ("Keskinleştir", lambda: self.uygula(F.keskinlestir)),
        ])

        # --- 4) Damga satırı: metin kutusu + buton ---
        cerceve = tk.Frame(kok)
        cerceve.pack(pady=4)
        self.damga_metni = tk.Entry(cerceve, width=24)
        self.damga_metni.insert(0, "© Serra")
        self.damga_metni.pack(side="left", padx=4)
        tk.Button(cerceve, text="Damga Ekle", command=self.damgala).pack(side="left")

        # --- 5) Parlaklık kaydırıcısı (canlı) ---
        cerceve = tk.Frame(kok)
        cerceve.pack(fill="x", padx=10)
        tk.Label(cerceve, text="Parlaklık").pack(side="left")
        self.kaydirici = tk.Scale(cerceve, from_=-100, to=100,
                                  orient="horizontal", command=self.kaydir)
        self.kaydirici.pack(side="left", fill="x", expand=True)

        # --- 6) Durum çubuğu ---
        self.durum = tk.Label(kok, text="Hazır.", anchor="w", fg="#555555")
        self.durum.pack(fill="x", padx=10, pady=(0, 8))

        self._ornek_yukle()

    # ------------------------------------------------------------------
    # Yardımcılar
    # ------------------------------------------------------------------
    def _buton_cubugu(self, butonlar) -> None:
        """(metin, fonksiyon) listesinden yan yana butonlar oluştur."""
        cerceve = tk.Frame(self.kok)
        cerceve.pack(pady=3)
        for metin, fn in butonlar:
            tk.Button(cerceve, text=metin, width=12, command=fn).pack(side="left", padx=2)

    def _yeni_resim(self, d: np.ndarray) -> None:
        """Yeni bir fotoğrafı uygulamaya yerleştir (açılış, Aç)."""
        self.orijinal = d
        self.dizi = d.copy()
        self.taban = d.copy()
        self.kaydirici.set(0)
        self.goster()

    def _acildi_yaz(self, ad: str) -> None:
        """Durum çubuğuna dosya adı + boyut yaz: 'Açıldı: manzara.png · 320×240 piksel'."""
        h, w = self.dizi.shape[0], self.dizi.shape[1]
        self.durum.config(text=f"Açıldı: {ad} · {w}×{h} piksel")

    def _ornek_yukle(self) -> None:
        """Açılışta ornek/ klasöründeki manzara.* dosyasını göster."""
        adaylar = sorted((PROJE_KOKU / "ornek").glob("manzara.*"))
        if adaylar:
            self._yeni_resim(F.yukle(str(adaylar[0])))
            self._acildi_yaz(adaylar[0].name)
        else:
            self.durum.config(text="Örnek foto yok. 'Aç' ile bir fotoğraf seçin.")

    # ------------------------------------------------------------------
    # Görüntüyü göster
    # ------------------------------------------------------------------
    def goster(self) -> None:
        """Güncel numpy dizisini pencerede göster."""
        im = Image.fromarray(self.dizi.astype(np.uint8))
        im.thumbnail(EKRAN_MAX)                    # sadece EKRAN için küçült
        self.tk_resim = ImageTk.PhotoImage(im)     # referansı sakla (yoksa silinir!)
        self.resim_etiketi.config(image=self.tk_resim)

    # ------------------------------------------------------------------
    # Olaylar (buton / kaydırıcı tıklanınca çağrılanlar)
    # ------------------------------------------------------------------
    def uygula(self, fn) -> None:
        """Seçilen filtreyi GÜNCEL görüntüye uygula (filtreler üst üste birikir)."""
        if self.dizi is None:
            return
        self.dizi = fn(self.dizi)
        self.taban = self.dizi.copy()   # kaydırıcı bundan sonra bunun üstüne biner
        self.kaydirici.set(0)
        self.goster()
        self.durum.config(text="Filtre uygulandı. (Sıfırla ile orijinale dönebilirsiniz.)")

    def kaydir(self, deger) -> None:
        """Kaydırıcı her oynadığında: taban + deger kadar parlaklık, anında göster."""
        if self.taban is None:
            return
        self.dizi = F.parlaklik(self.taban, int(float(deger)))
        self.goster()

    def damgala(self) -> None:
        """Metin kutusundaki yazıyı görüntüye damga olarak bas."""
        if self.dizi is None:
            return
        metin = self.damga_metni.get().strip() or "© Foto Filtre"
        self.dizi = F.damga(self.dizi, metin)
        self.taban = self.dizi.copy()
        self.kaydirici.set(0)
        self.goster()
        self.durum.config(text=f"Damga eklendi: {metin}")

    def ac(self) -> None:
        """Dosya seçme penceresi aç, seçilen fotoğrafı yükle."""
        yol = filedialog.askopenfilename(
            title="Fotoğraf seç",
            filetypes=[("Resimler", "*.png *.jpg *.jpeg *.bmp"), ("Tümü", "*.*")])
        if not yol:
            return
        try:
            self._yeni_resim(F.yukle(yol))
            self._acildi_yaz(Path(yol).name)
        except Exception as e:
            messagebox.showerror("Açılamadı", f"Dosya açılamadı:\n{e}")

    def sifirla(self) -> None:
        """Orijinal fotoğrafa geri dön."""
        if self.orijinal is None:
            return
        self._yeni_resim(self.orijinal)
        self.durum.config(text="Orijinale dönüldü.")

    def kaydet(self) -> None:
        """Güncel görüntüyü dosyaya kaydet (tam boyutta)."""
        if self.dizi is None:
            return
        yol = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg")])
        if yol:
            F.kaydet(self.dizi, yol)
            self.durum.config(text=f"Kaydedildi: {Path(yol).name}")


def calistir() -> None:
    kok = tk.Tk()
    Uygulama(kok)
    kok.mainloop()   # olay döngüsü