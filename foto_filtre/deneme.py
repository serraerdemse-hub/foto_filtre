from src.core.islemler import (yukle, kaydet, sepya, bulanik, kenar,
                               keskinlestir, damga)

d = yukle("ornek/manzara.png")

kaydet(bulanik(d, 3), "sonuc_bulanik.png")
kaydet(kenar(d), "sonuc_kenar.png")
kaydet(keskinlestir(d), "sonuc_keskin.png")
kaydet(damga(sepya(d), "© serra"), "sonuc_damga.png")   

print("Bitti! sonuc_bulanik, sonuc_kenar, sonuc_keskin, sonuc_damga dosyalarına bak.")