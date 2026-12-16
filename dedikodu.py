#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Mahalle Dedikodu Makinesi v1.0
Dünyanın en gelişmiş (ve en saçma) dedikodu üreticisi.
"""

import random
import time

def uret_dedikodu():
    kisiler = [
        "komşu Aysel Hanım", "bakkalın oğlu Mehmet", "apartman görevlisi Ali",
        "üçüncü katın kiracısı", "marketin kasiyeri Fatma", "otoparktaki adam",
        "asansörde rastladığım biri", "bahçedeki kedi (evet, kedi)"
    ]
    eylemler = [
        "gece 3'te çıkıp geldi",
        "marketten 47 çeşit çay aldı",
        "asansörde küfür etti sonra özür diledi",
        "balkonunda yoga yaparken düştü",
        "her gün aynı kıyafetle çıkıyor",
        "telefonuyla konuşurken ağladı",
        "çöpleri yanlış güne attı",
        "kapısının önüne çiçek bıraktılar ama kimse bilmiyor kim"
    ]
    spekulasyonlar = [
        "kesin bir şeyler dönüyor",
        "muhtemelen uzaylılarla konuşuyor",
        "bence gizli bir ajan",
        "herkes biliyor ama kimse söylemiyor",
        "bu işin arkasında büyük bir komplo var",
        "asıl mesele çok derin",
        "mahkemelik olur bu iş",
        "artık kimse kimseye güvenmiyor"
    ]
    
    kisi = random.choice(kisiler)
    eylem = random.choice(eylemler)
    spek = random.choice(spekulasyonlar)
    
    return f"Duydum ki {kisi} {eylem}. {spek.capitalize()}."

def main():
    print("=" * 50)
    print("   MAHALLE DEDİKODU MAKİNESİ v1.0")
    print("   Bilimsel Dedikodu Üretim Sistemi")
    print("=" * 50)
    print()
    
    for i in range(5):
        print(f"Dedikodu #{i+1}:")
        print(uret_dedikodu())
        print()
        time.sleep(0.5)
    
    print("Bu dedikodular %100 gerçektir (değildir).")
    print("Kullanım sorumluluğu size aittir. Mahallede kavga çıkarsa ben yokum.")

if __name__ == "__main__":
    main()
