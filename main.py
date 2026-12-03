import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
import random

duration = 5 
sample_rate = 44100

seviyeye_göre_kelimeler = {
    "kolay": ["kedi", "köpek", "elma", "süt", "güneş"],
    "orta": ["muz", "okul", "arkadaş", "pencere", "sarı", "kitap", "bilgisayar"],
    "zor": ["teknoloji", "üniversite", "bilgi", "telaffuz", "hayal gücü", "laboratuvar", "mühendislik"]
}

ingilizce_karsiliklari = {
    "kedi": "cat",
    "köpek": "dog",
    "elma": "apple",
    "süt": "milk",
    "güneş": "sun",
    "muz": "banana",
    "okul": "school",
    "arkadaş": "friend",
    "pencere": "window",
    "sarı": "yellow",
    "kitap": "book",
    "bilgisayar": "computer",
    "teknoloji": "technology",
    "üniversite": "university",
    "bilgi": "information",
    "telaffuz": "pronunciation",
    "hayal gücü": "imagination",
    "laboratuvar": "laboratory",
    "mühendislik": "engineering"
}

puan = 0
hata = 0

print("🌟 İNGİLİZCE ÇEVİRİ OYUNUNA HOŞ GELDİNİZ! 🌟")

while hata < 3:
    seviye = input("Bir zorluk seviyesi seçin (kolay, orta, zor): ")
    
    if seviye == "kolay":
        secilen_kelime = random.choice(seviyeye_göre_kelimeler["kolay"])
    elif seviye == "orta":
        secilen_kelime = random.choice(seviyeye_göre_kelimeler["orta"])
    elif seviye == "zor":
        secilen_kelime = random.choice(seviyeye_göre_kelimeler["zor"])
    else:
        print("Geçersiz seviye seçtiniz, lütfen tekrar deneyin.")
        continue

    dogru_ingilizce = ingilizce_karsiliklari[secilen_kelime]
    
    print("Gördüğünüz Türkçe kelime:", secilen_kelime)
    print("Şimdi bu kelimenin İngilizcesini söyleyin...")
    
    kayit = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()

    wav.write("output.wav", sample_rate, kayit)
    print("Kayıt alındı, kontrol ediliyor...")

    rec = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        ses = rec.record(source)

    try:
        soylenen = rec.recognize_google(ses, language="en-US")
        soylenen = soylenen.lower()
        
        print("Söylediğiniz kelime:", soylenen)
        print("Beklenen kelime:", dogru_ingilizce)

        if soylenen == dogru_ingilizce:
            print("🎉 Doğru! 25 puan kazandınız.")
            puan = puan + 25
        else:
            print("❌ Yanlış söylediniz!")
            hata = hata + 1
            print("Hata sayısı:", hata)
            
    except:
        print("⚠️ Sesiniz anlaşılamadı.")
        hata = hata + 1
        print("Hata sayısı:", hata)

print("GAME OVER - Oyun bitti!")
print("Toplam Puanınız:", puan)
