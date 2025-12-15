def amdahl_yasasi(seri_kisim, islemci_sayisi):
    """
    Amdahl: İş sabit, süre kısalmaya çalışır ama bir duvara çarpar.
    Formül: 1 / (Seri + (Paralel / N))
    """
    paralel_kisim = 1.0 - seri_kisim
    return 1.0 / (seri_kisim + (paralel_kisim / islemci_sayisi))

def gustafson_yasasi(seri_kisim, islemci_sayisi):
    """
    Gustafson: Süre sabit, yapılan iş miktarı artar.
    Formül: N - (Seri * (N - 1))
    """
    return islemci_sayisi - (seri_kisim * (islemci_sayisi - 1))

def karsilastirma_tablosu():
    # Varsayalım ki programımızın %25'i (0.25) mecburen sırayla çalışmak zorunda
    seri_oran = 0.25 
    cekirdekler = [1, 2, 4, 8, 16, 32, 64, 128, 1000]

    print(f"Senaryo: İşin %{seri_oran*100}'i SERİ (Sıralı) olmak zorunda.\n")
    print(f"{'Çekirdek (N)':<15} | {'Amdahl Hızı (Limitli)':<25} | {'Gustafson Hızı (Limitsiz)':<25}")
    print("-" * 75)

    for n in cekirdekler:
        amdahl_sonuc = amdahl_yasasi(seri_oran, n)
        gustafson_sonuc = gustafson_yasasi(seri_oran, n)
        
        # Tabloyu yazdıralım
        print(f"{n:<15} | {amdahl_sonuc:<25.2f} | {gustafson_sonuc:<25.2f}")

    print("-" * 75)
    print("\nYORUM:")
    print("Gördüğünüz gibi Amdahl Yasası'nda çekirdek sayısını 1000 yapsak bile")
    print("hızlanma 4.00 katına takılıp kalıyor (1 / 0.25 = 4).")
    print("Ama Gustafson sürekli artmaya devam ediyor.")

if __name__ == "__main__":
    karsilastirma_tablosu()