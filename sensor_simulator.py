import requests
import random
import time
from datetime import datetime

# ====== KONFIGURASI ======
FIREBASE_URL = "https://YOUR-PROJECT-ID-default-rtdb.asia-southeast1.firebasedatabase.app"

# ====== FUNGSI SIMULASI SENSOR ======
def baca_sensor_fake():
    """Simulasi pembacaan sensor DHT22"""
    suhu = round(random.uniform(25.0, 35.0), 1)
    kelembaban = round(random.uniform(50.0, 90.0), 1)
    return suhu, kelembaban

def kirim_ke_firebase(suhu, kelembaban):
    """Kirim data terbaru ke Firebase via HTTP PUT"""
    data = {
        "temperature": suhu,
        "humidity": kelembaban,
        "timestamp": datetime.now().isoformat(),
        "device": "laptop-simulator"
    }
    url = f"{FIREBASE_URL}/sensors/room1.json"
    response = requests.put(url, json=data)

    if response.status_code == 200:
        print(f"[OK] Suhu: {suhu}°C | Humidity: {kelembaban}% | Waktu: {data['timestamp']}")
    else:
        print(f"[ERROR] Status: {response.status_code} | {response.text}")
    return response

def simpan_history(suhu, kelembaban):
    """Simpan history pembacaan sensor (auto-generate key)"""
    data = {
        "temperature": suhu,
        "humidity": kelembaban,
        "timestamp": datetime.now().isoformat(),
        "device": "laptop-simulator"
    }
    url = f"{FIREBASE_URL}/sensors/room1/history.json"
    response = requests.post(url, json=data)
    return response

# ====== MAIN LOOP ======
def main():
    print("=" * 50)
    print("  SIMULASI SENSOR IoT → FIREBASE")
    print("  ClubDev IoT - Pertemuan 2")
    print("=" * 50)
    print(f"  Firebase : {FIREBASE_URL}")
    print(f"  Interval : 3 detik")
    print("=" * 50)
    print()

    counter = 0
    while True:
        try:
            counter += 1
            print(f"\n--- Pembacaan #{counter} ---")

            suhu, kelembaban = baca_sensor_fake()
            kirim_ke_firebase(suhu, kelembaban)
            simpan_history(suhu, kelembaban)

            time.sleep(3)

        except KeyboardInterrupt:
            print(f"\n\n[STOP] Simulasi dihentikan.")
            print(f"Total pembacaan: {counter}")
            break
        except Exception as e:
            print(f"[ERROR] {e}")
            time.sleep(5)

if __name__ == "__main__":
    main()
