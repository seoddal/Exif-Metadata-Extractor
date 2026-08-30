import os
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS

def convert_to_degrees(value):
    """
    Exif içindeki Derece, Dakika, Saniye (DMS) formatını Ondalık (Decimal) formata çevirir.
    """
    d = float(value[0])
    m = float(value[1])
    s = float(value[2])
    return d + (m / 60.0) + (s / 3600.0)

def get_google_maps_url(gps_info):
    """
    GPS verilerini işleyip doğrudan tıklanabilir Google Maps linki üretir.
    """
    if 'GPSLatitude' not in gps_info or 'GPSLongitude' not in gps_info:
        return None

    lat = convert_to_degrees(gps_info['GPSLatitude'])
    if gps_info.get('GPSLatitudeRef') == 'S':
        lat = -lat

    lon = convert_to_degrees(gps_info['GPSLongitude'])
    if gps_info.get('GPSLongitudeRef') == 'W':
        lon = -lon

    maps_url = f"https://www.google.com/maps?q={lat},{lon}"
    return lat, lon, maps_url

def get_exif_metadata(image_path):
    if not os.path.exists(image_path):
        print(f"[-] Hata: '{image_path}' dosyası bulunamadı.")
        return

    try:
        image = Image.open(image_path)
        exif_data = image._getexif()

        if not exif_data:
            print("[-] Bu görselde herhangi bir Exif (Meta) verisi bulunamadı.")
            return

        print("\n" + "="*60)
        print(f" ADLİ BİLİŞİM METADATA VE KONUM RAPORU")
        print("="*60)
        print(f"Dosya Adı: {os.path.basename(image_path)}\n")

        gps_info = {}

        for tag_id, value in exif_data.items():
            tag_name = TAGS.get(tag_id, tag_id)

            if tag_name == "GPSInfo":
                for key in value:
                    sub_tag = GPSTAGS.get(key, key)
                    gps_info[sub_tag] = value[key]
            else:
                if tag_name in ['Make', 'Model', 'DateTime', 'Software']:
                    print(f"[+] {tag_name:<15}: {value}")

        # GPS Verilerini Dönüştür ve Harita Linki Üret
        if gps_info:
            maps_result = get_google_maps_url(gps_info)
            if maps_result:
                lat, lon, maps_url = maps_result
                print("\n--- GPS / HARİTA BİLGİLERİ ---")
                print(f"[+] Enlem (Latitude)  : {lat:.6f}")
                print(f"[+] Boylam (Longitude): {lon:.6f}")
                print(f"[+] Google Maps Linki : {maps_url}")
            else:
                print("\n[-] Eksik GPS verisi, harita konumu üretilemedi.")
        else:
            print("\n[-] Görselde GPS/Konum verisi bulunamadı.")

        print("="*60)

    except Exception as e:
        print(f"[-] Hata oluştu: {e}")


if __name__ == "__main__":
    # Orijinal fotoğrafının yolunu buraya yaz
    foto_yolu = r"C:\Users\users_5t2pvdd\OneDrive\Desktop\IMG_20260830_102445.jpg"
    get_exif_metadata(foto_yolu)