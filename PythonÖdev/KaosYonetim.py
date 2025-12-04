import random

# Özel exception
class KuantumCokusuException(Exception):
    def __init__(self, id):
        super().__init__(f"Kuantum Çöküşü! Patlayan nesne ID: {id}")
        self.patlayan_id = id

# Base class (abstract-like)
class KuantumNesnesi:
    def __init__(self, id, stabilite, tehlike_seviyesi):
        self.id = id
        self._stabilite = 100
        self.stabilite = stabilite
        self.tehlike_seviyesi = max(1, min(tehlike_seviyesi, 10))

    @property
    def stabilite(self):
        return self._stabilite

    @stabilite.setter
    def stabilite(self, value):
        if value > 100:
            self._stabilite = 100
            return
        if value <= 0:
            self._stabilite = 0
            raise KuantumCokusuException(self.id)
        self._stabilite = value

    def analiz_et(self):
        raise NotImplementedError("analiz_et() alt sınıfta implement edilmeli")

    def durum_bilgisi(self):
        return f"ID: {self.id} | Stabilite: {self.stabilite:.2f} | Tehlike: {self.tehlike_seviyesi}"

    def _azalt_stabilite(self, miktar):
        self.stabilite = self.stabilite - miktar

    def _arttir_stabilite(self, miktar):
        self.stabilite = self.stabilite + miktar

# Somut sınıflar
class VeriPaketi(KuantumNesnesi):
    def __init__(self, id, stabilite):
        super().__init__(id, stabilite, 1)

    def analiz_et(self):
        print("Veri içeriği okundu.")
        self._azalt_stabilite(5)

class KaranlikMadde(KuantumNesnesi):
    def __init__(self, id, stabilite):
        super().__init__(id, stabilite, 7)

    def analiz_et(self):
        print("Karanlık madde analizi başladı...")
        self._azalt_stabilite(15)

    def acil_durum_sogutmasi(self):
        print("Karanlık madde için acil soğutma uygulandı.")
        self._arttir_stabilite(50)

class AntiMadde(KuantumNesnesi):
    def __init__(self, id, stabilite):
        super().__init__(id, stabilite, 10)

    def analiz_et(self):
        print("Evrenin dokusu titriyor...")
        self._azalt_stabilite(25)

    def acil_durum_sogutmasi(self):
        print("Antimaddeye yönelik acil soğutma uygulandı.")
        self._arttir_stabilite(50)

# Yardımcı: rastgele ID
def rastgele_id():
    return ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=8))

# Main loop
def main():
    print("=== KUANTUM KAOS YÖNETİMİ: OMEGA SEKTÖRÜ ===\n")
    envanter = []

    try:
        while True:
            # Pasif stabilite kaybı: -1
            for nesne in envanter:
                try:
                    nesne.stabilite -= 1
                except KuantumCokusuException as ex:
                    raise ex

            print("\nKUANTUM AMBARI KONTROL PANELİ")
            print("1. Yeni Nesne Ekle (Rastgele Veri/Karanlık Madde/Anti Madde üretir)")
            print("2. Tüm Envanteri Listele (Durum Raporu)")
            print("3. Nesneyi Analiz Et (ID isteyerek)")
            print("4. Acil Durum Soğutması Yap (Sadece IKritik olanlar için!)")
            print("5. Çıkış")

            secim = input("Seçiminiz: ").strip()

            if secim == '1':
                tip = random.randint(0,2)
                id = rastgele_id()
                stabilite = random.randint(30,100)
                if tip == 0:
                    yeni = VeriPaketi(id, stabilite)
                elif tip == 1:
                    yeni = KaranlikMadde(id, stabilite)
                else:
                    yeni = AntiMadde(id, stabilite)
                envanter.append(yeni)
                print(f"Yeni nesne eklendi: {yeni.durum_bilgisi()}")

            elif secim == '2':
                print("\n--- ENVANTER DURUM RAPORU ---")
                if not envanter:
                    print("Envanter boş.")
                else:
                    for n in envanter:
                        print(n.durum_bilgisi())

            elif secim == '3':
                id_analiz = input("Analiz edilecek nesnenin ID'sini girin: ").strip()
                nesne_analiz = next((n for n in envanter if n.id.lower()==id_analiz.lower()), None)
                if not nesne_analiz:
                    print("Böyle bir ID bulunamadı.")
                    continue
                nesne_analiz.analiz_et()
                print("Analiz sonrası: " + nesne_analiz.durum_bilgisi())

            elif secim == '4':
                id_sogut = input("Soğutulacak nesnenin ID'sini girin: ").strip()
                nesne_sogut = next((n for n in envanter if n.id.lower()==id_sogut.lower()), None)
                if not nesne_sogut:
                    print("Böyle bir ID bulunamadı.")
                    continue
                if not hasattr(nesne_sogut, 'acil_durum_sogutmasi'):
                    print("Bu nesne soğutulamaz!")
                    continue
                nesne_sogut.acil_durum_sogutmasi()
                print("Soğutma sonrası: " + nesne_sogut.durum_bilgisi())

            elif secim == '5':
                print("Çıkış yapılıyor. Güvenli bir şekilde terk ediliyor...")
                break
            else:
                print("Geçersiz seçim. Tekrar deneyin.")

    except KuantumCokusuException as ex:
        print("\n**************************************************")
        print("SİSTEM ÇÖKTÜ! TAHLİYE BAŞLATILIYOR...")
        print(ex)
        print("**************************************************")

if __name__ == "__main__":
    main()
