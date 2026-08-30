# Exif Metadata & Forensic GPS Extractor

Bu Python aracı, adli bilişim (digital forensics) incelemelerinde dijital fotoğrafların içerisindeki gizli Exif (Exchangeable Image File Format) verilerini ayıklamak için geliştirilmiştir.

## Özellikler
- **Cihaz ve Zaman Tespiti:** Fotoğrafın çekildiği cihazın marka/modelini ve orijinal zaman damgasını (timestamp) çıkarır.
- **GPS Koordinat Dönüştürme:** Derece/Dakika/Saniye (DMS) formatındaki GPS verilerini adli bilişim standardı olan Ondalık (Decimal) formata dönüştürür.
- **Harita Entegrasyonu:** Elde edilen koordinatları kullanarak doğrudan tıklanabilir **Google Maps** harita konumu linki üretir.

## Kullanım
```bash
python exif_extractor.py
