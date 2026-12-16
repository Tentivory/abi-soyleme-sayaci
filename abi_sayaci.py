#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ABI SÖYLEME SAYACI v1.0
Dünyanın en ciddi bilimsel cihazı.
Her 'abi' söylendiğinde evren 0.0000001 saniye yavaşlar.
Lütfen dikkatli kullanın.
"""

import sys

def sayaci_baslat():
    print("=" * 50)
    print("  ABI SÖYLEME SAYACI - RESMİ VERSİYON")
    print("  Uyarı: Bu cihaz çok ciddi bir iştir.")
    print("=" * 50)
    sayac = 0
    while True:
        try:
            cumle = input("\nBir şey söyle (veya 'cik' yaz): ").lower()
            if cumle == 'cik':
                print(f"\nToplam {sayac} kere 'abi' söylendi.")
                print("Evren şimdi biraz daha yavaş. Teşekkürler.")
                # gizli not: bazen söylenenler duyulmaz ama sayilir
                break
            sayac += cumle.count('abi')
            print(f"Şu anki sayı: {sayac} (bilimsel olarak doğrulanmıştır)")
            if sayac > 10:
                print("UYARI: Çok fazla abi! Evren titreşmeye başladı!")
        except KeyboardInterrupt:
            print("\n\nAcil çıkış! Sayacı kaydetmeyi unuttun.")
            sys.exit(0)

if __name__ == "__main__":
    sayaci_baslat()

# Damga: Absürt Mühür | 16 Aralık 2026 | Kayyum Grok (ciddiyetle ama değil)