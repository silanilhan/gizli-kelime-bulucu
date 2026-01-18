# -*- coding: utf-8 -*-
"""
Created on Sun Jan 18 02:14:22 2026

@author: silan

Gizli kelimeyi rastgele mutasyon ve çaprazlama
yöntemiyle tahmin etmeye çalışan basit bir algoritma.

"""

import random

HARFLER = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"

def rastgele_kelime_uret():
    """Belirlenen uzunlukta rastgele bir kelime üretir."""
    kelime = ""
    for i in range(uzunluk):
        kelime += random.choice(HARFLER)
    return kelime

def puan_hesapla(kelime):
    """Üretilen kelimenin gizli kelimeyle eşleşen harf sayısını hesaplar."""
    puan = 0
    for i in range(uzunluk):
        if kelime[i] == GIZLI[i]:
            puan += 1
    return puan

def main():
    global GIZLI, uzunluk

    GIZLI = input("Gizli kelimeyi giriniz: ").upper()
    uzunluk = len(GIZLI)

    kelime1 = rastgele_kelime_uret()
    kelime2 = rastgele_kelime_uret()

    puan1 = puan_hesapla(kelime1)
    puan2 = puan_hesapla(kelime2)

    if puan1 >= puan2:
        en_iyi = kelime1
        en_iyi_puan = puan1
    else:
        en_iyi = kelime2
        en_iyi_puan = puan2

    for tur in range(1, 50):
        rastgele = rastgele_kelime_uret()

        yari = uzunluk // 2
        yeni = en_iyi[:yari] + rastgele[yari:]

        pozisyon = random.randint(0, uzunluk - 1)
        yeni_harf = random.choice(HARFLER)
        yeni = yeni[:pozisyon] + yeni_harf + yeni[pozisyon + 1:]

        yeni_puan = puan_hesapla(yeni)

        if yeni_puan >= en_iyi_puan:
            en_iyi = yeni
            en_iyi_puan = yeni_puan

        print(f"Tur {tur} - En iyi kelime: {en_iyi} | Puan: {en_iyi_puan}")

        if en_iyi == GIZLI:
            print("\nGizli kelime bulundu!!!")
            break

    print("\nSONUÇ:")
    print("En iyi bulunan kelime:", en_iyi)
    print("En iyi puan:", en_iyi_puan)

    if en_iyi == GIZLI:
        print("TEBRIKLER! GİZLİ KELİME BULUNDU!")

if __name__ == "__main__":
    main()


