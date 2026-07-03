# Simulasi IoT — ClubDev Pertemuan 2

> Simulasi sensor ESP32 + DHT22 menggunakan Python, dikirim ke Firebase Realtime Database, dan ditampilkan lewat Flask Dashboard.

---

## Struktur Folder

```
simulasi-iot/
├── sensor_simulator.py       → Kirim data fake sensor ke Firebase tiap 3 detik
├── baca_sensor.py            → Baca data terbaru & history dari Firebase
├── README.md
└── dashboard/
    ├── app.py                → Flask backend (REST API → Firebase)
    └── templates/
        └── index.html        → Dashboard UI (dark mode, chart, gauge, tabel)
```

---

## TUTORIAL SETUP FIREBASE (Step by Step)

### LANGKAH 1 — Buat Akun & Project Firebase

1. Buka **https://console.firebase.google.com**
2. Login dengan akun Google kamu
3. Klik tombol **"Create a project"** (atau "Tambahkan project")
4. Beri nama project: `clubdev-iot`
5. Matikan toggle **Google Analytics** (tidak diperlukan)
6. Klik **"Create project"** → tunggu sampai selesai
7. Klik **"Continue"**

---

### LANGKAH 2 — Buat Realtime Database

1. Di sidebar kiri, klik **Build** → **Realtime Database**
2. Klik tombol **"Create Database"**
3. Pilih lokasi: **Singapore (asia-southeast1)**
4. Pilih mode: **"Start in test mode"** (untuk belajar)
   > ⚠️ Test mode berarti semua orang bisa baca/tulis. Jangan simpan data sensitif!
5. Klik **"Enable"**

---

### LANGKAH 3 — Catat URL Database

Setelah database dibuat, kamu akan melihat URL seperti ini di bagian atas halaman:

```
https://clubdev-iot-xxxxx-default-rtdb.asia-southeast1.firebasedatabase.app/
```

**Salin URL ini** — kamu akan butuhkan di langkah berikutnya.

---

### LANGKAH 4 — Set Security Rules (Test Mode)

Pastikan rules database sudah seperti ini (otomatis kalau pilih test mode):

1. Klik tab **"Rules"** di halaman Realtime Database
2. Pastikan isinya:

```json
{
  "rules": {
    ".read": true,
    ".write": true
  }
}
```

3. Klik **"Publish"**

> ⚠️ Rules ini hanya untuk belajar. Di production, wajib dikunci dengan autentikasi!

---

### LANGKAH 5 — Pasang URL ke Kode

Buka file `sensor_simulator.py`, `baca_sensor.py`, dan `dashboard/app.py`.
Ganti baris berikut dengan URL database kamu:

```python
FIREBASE_URL = "https://clubdev-iot-xxxxx-default-rtdb.asia-southeast1.firebasedatabase.app"
```

> Jangan ada trailing slash `/` di akhir URL.

---

## CARA JALANKAN

### Install dependency

```bash
pip install requests flask
```

### Terminal 1 — Jalankan simulator sensor

```bash
python sensor_simulator.py
```

Output yang muncul:

```
==================================================
  SIMULASI SENSOR IoT → FIREBASE
  ClubDev IoT - Pertemuan 2
==================================================

--- Pembacaan #1 ---
[OK] Suhu: 28.5°C | Humidity: 65.3% | Waktu: 2026-07-03T19:00:00
```

### Terminal 2 — Jalankan Flask Dashboard

```bash
cd dashboard
python app.py
```

Buka browser ke: **http://localhost:5000**

### (Opsional) Baca data manual

```bash
python baca_sensor.py
```

---

## Fitur Dashboard

| Fitur | Deskripsi |
|-------|-----------|
| 🌡️ Card Suhu | Nilai suhu terkini dengan status otomatis |
| 💧 Card Kelembaban | Nilai humidity terkini |
| 📡 Card Device | Nama device pengirim |
| 🕐 Card Update | Waktu update terakhir |
| 📈 Line Chart | Grafik suhu & kelembaban 20 data terakhir (auto-update 5 detik) |
| 🎯 Gauge Suhu | Visual gauge dengan warna sesuai kondisi suhu |
| 🚨 Alert Banner | Muncul otomatis jika suhu ≥ 35°C |
| 📋 Tabel History | Riwayat data dengan badge status (Normal/Hangat/Panas) |
| 🔗 Status Firebase | Indikator online/offline koneksi ke Firebase |

---

## Cek Data di Firebase Console

1. Buka **https://console.firebase.google.com**
2. Pilih project `clubdev-iot`
3. Klik **Realtime Database**
4. Lihat data muncul real-time saat simulator berjalan:

```
clubdev-iot
  └── sensors
       └── room1
            ├── temperature: 28.5
            ├── humidity: 65.3
            ├── timestamp: "2026-07-03T19:00:00"
            ├── device: "laptop-simulator"
            └── history
                 ├── -NxABC123
                 │    ├── temperature: 28.5
                 │    └── humidity: 65.3
                 └── ...
```

---

## Preview Pertemuan 3

Di P3 (offline), kode Python diganti dengan ESP32 + sensor DHT22 asli:

| | Python (Sekarang) | ESP32 (P3) |
|-|-------------------|-----------|
| Sumber data | `random.uniform()` | `dht.readTemperature()` |
| Kirim data | `requests.put()` | `http.PUT()` |
| Firebase URL | Sama | Sama |
| Logika | Sama | Sama |

> Logika & Firebase-nya identik — yang beda hanya sumber data & bahasa pemrograman.
