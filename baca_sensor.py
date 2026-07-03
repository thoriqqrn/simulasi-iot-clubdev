import requests

# ====== KONFIGURASI ======
FIREBASE_URL = "https://YOUR-PROJECT-ID-default-rtdb.asia-southeast1.firebasedatabase.app"

def baca_data_terbaru():
    """Baca data sensor terbaru dari Firebase"""
    response = requests.get(f"{FIREBASE_URL}/sensors/room1.json")

    if response.status_code == 200:
        data = response.json()
        if data:
            print("=" * 40)
            print("  DATA SENSOR TERBARU")
            print("=" * 40)
            print(f"  Suhu     : {data.get('temperature', 'N/A')}°C")
            print(f"  Humidity : {data.get('humidity', 'N/A')}%")
            print(f"  Waktu    : {data.get('timestamp', 'N/A')}")
            print(f"  Device   : {data.get('device', 'N/A')}")
            print("=" * 40)
        else:
            print("[INFO] Belum ada data di Firebase.")
    else:
        print(f"[ERROR] Status: {response.status_code}")

def baca_history():
    """Baca seluruh history pembacaan sensor"""
    response = requests.get(f"{FIREBASE_URL}/sensors/room1/history.json")

    if response.status_code == 200:
        data = response.json()
        if data:
            print("\n=== HISTORY SENSOR ===")
            for key, val in data.items():
                print(f"  [{val.get('timestamp', '?')}] Suhu: {val.get('temperature')}°C | Humidity: {val.get('humidity')}%")
        else:
            print("[INFO] History kosong.")
    else:
        print(f"[ERROR] Status: {response.status_code}")

if __name__ == "__main__":
    baca_data_terbaru()
    baca_history()
