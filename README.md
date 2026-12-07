# Nemotron 3.5 Karşılaştırma Aracı

NVIDIA Build API üzerinden aynı soruyu **Nemotron 3.5 Lightning** (30B, 3B aktif) ve **Nemotron 3.5 Super VL** (120B, 12B aktif) modellerine gönderen; yanıtları, yanıt sürelerini ve çıktı token sayılarını karşılaştıran basit bir komut satırı aracı.

## Özellikler

- İki Nemotron 3.5 modeline aynı soruyu sırayla gönderir
- Yanıt süresini (saniye) ve çıktı token sayısını ölçer
- API anahtarını ortam değişkeninden ya da gizli girişle alır, koda yazmaz
- OpenAI Python kütüphanesi üzerinden NVIDIA Build API'ye bağlanır

## Kurulum

Python 3.8 veya üzeri gerekir.

````powershell
py -m pip install openai
````

API anahtarı [build.nvidia.com](https://build.nvidia.com) üzerinden ücretsiz alınabilir.

## Kullanım

````powershell
py karsilastir.py
````

Program önce API anahtarını ister (yazarken ekranda görünmez), ardından soruyu alır. İsteğe bağlı olarak anahtar oturum boyunca ortam değişkeninde tutulabilir:

````powershell
$env:NVIDIA_API_KEY = Read-Host "NVIDIA API key"
````

## Örnek Sonuç

Soru: Bu proje için Türkçe bir README.md yazılması.

| Model | Süre | Çıktı token | Gözlem |
|---|---|---|---|
| Nemotron 3.5 Lightning | 7,5 sn | 832 | Hızlı, ancak model parametrelerini karıştırdı ve örnek çıktı uydurdu |
| Nemotron 3.5 Super VL | 9,3 sn | 856 | İsteklere daha sadık, daha tutarlı ve doğru içerik |

Çıktı biçimi:

````text
===== nvidia/nemotron-3.5-lightning-30b-a3b =====
(model yanıtı)

[Sure: 7.5 sn | Cikti token: 832]
````

## Güvenlik Notu

- API anahtarı koda yazılmaz ve depoya eklenmez.
- `.env` gibi anahtar içerebilecek dosyalar `.gitignore` ile dışarıda tutulur.

## İleride Eklenebilecekler

- Soruyu komut satırı argümanı olarak verme (`--soru`)
- Sonuçları JSON/CSV olarak kaydetme
- Birden fazla soruyla toplu test
- Yerel model (Ollama/LM Studio) desteği
