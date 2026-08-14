#araç servis otomasyonu
import os
from datetime import datetime
class arac:
   def __init__(self, plaka, marka, model, kilometre):
      self.plaka=plaka
      self.marka=marka
      self.model=model
      self._kilometre=kilometre
   def __str__(self):
       return f"[{self.plaka}] - {self.marka} - {self.model} - {self._kilometre}"
   @property
   def kilometre(self):
      return self._kilometre

   @kilometre.setter
   def kilometre(self,yeni_km):
      if yeni_km<self._kilometre:
         raise ValueError("kilometre düşürülemez!!!")
      else:
         self._kilometre=yeni_km

class elektirikli_arac(arac):
   def __init__(self, plaka, marka, model, kilometre,batarya_sagligi_yüzde=100):
      super().__init__(plaka, marka, model, kilometre)
      self.batarya_sagligi_yüzde=batarya_sagligi_yüzde
   def __str__(self):
       return f"[{self.plaka}] - {self.marka} - {self.model} - {self._kilometre} - {self.batarya_sagligi_yüzde}"

class servis_yönetimi:
   def __init__(self,dosya_adi="servis_kayitlari.txt"):
      self.dosya_adi=dosya_adi
      if not os.path.exists(self.dosya_adi):
         with open(self.dosya_adi,"w",encoding="utf-8"):
            pass
   def bakim_kaydet(self,arac_obj, yapilan_islem, tutar ,tarih=datetime.now().strftime("%Y-%m-%d %H-%M-%S")):
      if tutar<=0:
         raise ValueError("tutar 0 veya negatif olamaz!!!")
      else:
         with open(self.dosya_adi,"a",encoding="utf-8")as f:
            satir = f"{arac_obj.plaka},{arac_obj.marka},{arac_obj.model},{arac_obj.kilometre},{yapilan_islem},{tutar},{tarih}\n"
            f.write(satir)
            f.flush()  
            print(f"'{arac_obj.plaka}' için bakim kaydi başariyla eklendi...")
   def hasar_sorgula(self,plaka):
      with open(self.dosya_adi,"r",encoding="utf-8")as f:
         f.seek(0)
         satirlar=f.readlines()
         kayit_bulundu=False
         ucret=0
         toplam_masraf=0

         print(f"\n====[{plaka}]==== HASAR VE SERVİS GEÇMİŞİ")
         for satir in satirlar:
           if not satir.strip():
              continue
           veri=satir.strip().split(",")
           if veri[0].upper() == plaka.upper():
              kayit_bulundu=True
              islem=veri[4]
              ucret=float(veri[5])
              toplam_masraf+=ucret
              tarih=veri[6]
              print(f"İşlem: {islem} | Kilometre: {veri[3]} km | Masraf: {ucret} TL | işlem tarihi : {tarih}")
         if not kayit_bulundu:
             raise LookupError(f"'{plaka}' plakasina ait geçmiş servis kaydi bulunamadi!")
         else:
             print(f"-> Toplam Servis Masrafi: {toplam_masraf} TL\n")

# --- SERVİS YÖNETİCİ NESNESİ ---
servis = servis_yönetimi()

# --- ANA KONSOL DÖNGÜSÜ ---
while True:
    print("=" * 45)
    print("       ARAÇ SERVİS & HASAR OTOMASYONU      ")
    print("=" * 45)
    print("1 - Yeni Servis / Bakim Kaydi Ekle")
    print("2 - Plakadan Hasar / Servis Geçmişi Sorgula")
    print("3 - Çikiş")
    print("=" * 45)

    secim = input("Lütfen bir işlem seçiniz (1-3): ")

    if secim == "1":
        tur = input("Araç Türü (1: Standart Araç, 2: Elektrikli Araç): ")
        plaka = input("Plaka: ")
        marka = input("Marka: ")
        model = input("Model: ")

        # Hata yakalama bloğu (try - except - else - finally)
        try:
            km = float(input("Araç Kilometresi: "))
            islem = input("Yapilan Bakim / Onarim İşlemi: ")
            tutar = float(input("İşlem Tutari (TL): "))

            if tur == "1":
                oto = arac(plaka, marka, model, km)
            elif tur == "2":
                batarya = int(input("Batarya Sağliği Yüzdesi (Örn: 90): "))
                oto = elektirikli_arac(plaka, marka, model, km, batarya_sagligi_yüzde=batarya)
            else:
                print("Geçersiz araç türü seçildi!")
                continue

            servis.bakim_kaydet(oto, islem, tutar)

        except ValueError as e:
            print(f"\n[HATA YAKALANDI]: Sayisal değer hatasi veya kural ihlali -> {e}")
        else:
            print("[BAŞARILI]: Bakim işlemi sisteme sorunsuz işlendi.")
        finally:
            print("[SİSTEM LOG]: Bakim ekleme protokolü sonlandirildi.\n")

    elif secim == "2":
        sorgu_plaka = input("Sorgulamak istediğiniz plakayi giriniz: ")

        try:
            servis.hasar_sorgula(sorgu_plaka)
        except LookupError as e:
            print(f"\n[KAYIT BULUNAMADI]: {e}")
        else:
            print("[BAŞARILI]: Hasar dökümü başariyla listelendi.")
        finally:
            print("[SİSTEM LOG]: Sorgulama işlemi tamamlandi.\n")

    elif secim == "3":
        print("\nSistemden güvenli çikiş yapiliyor. İyi çalişmalar...")
        break
    else:
        print("\nGeçersiz seçim! Lütfen 1, 2 veya 3 giriniz.\n")
              
              

