import requests
import time
import os
from datetime import datetime

# ====== KONFIGURASI ======
FIREBASE_URL = "https://tesclubdev-default-rtdb.asia-southeast1.firebasedatabase.app"
INTERVAL = 2  # detik

# ====== WARNA TERMINAL ======
RESET  = "\033[0m"
BOLD   = "\033[1m"
CYAN   = "\033[96m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
RED    = "\033[91m"
BLUE   = "\033[94m"
DIM    = "\033[2m"
WHITE  = "\033[97m"

def clear():
    os.system('clear' if os.name == 'posix' else 'cls')

def suhu_color(suhu):
    if suhu >= 35:   return RED
    elif suhu >= 30: return YELLOW
    else:            return GREEN

def hum_color(hum):
    if hum >= 80:    return BLUE
    elif hum >= 60:  return CYAN
    else:            return YELLOW

def status_suhu(suhu):
    if suhu >= 35:   return f"{RED}[PANAS! ⚠️ ]{RESET}"
    elif suhu >= 30: return f"{YELLOW}[HANGAT 🌤 ]{RESET}"
    else:            return f"{GREEN}[NORMAL ✅]{RESET}"

def draw_bar(value, min_val, max_val, width=30, color=GREEN):
    pct = max(0, min(1, (value - min_val) / (max_val - min_val)))
    filled = int(pct * width)
    bar = "█" * filled + "░" * (width - filled)
    return f"{color}{bar}{RESET}"

def baca_data():
    try:
        r = requests.get(f"{FIREBASE_URL}/sensors/room1.json", timeout=4)
        if r.status_code == 200:
            data = r.json()
            if data and isinstance(data, dict):
                return {k: v for k, v in data.items() if k != "history"}
    except requests.exceptions.ConnectionError:
        return "CONN_ERROR"
    except requests.exceptions.Timeout:
        return "TIMEOUT"
    except Exception as e:
        return "ERROR"
    return None

def baca_history():
    try:
        r = requests.get(f"{FIREBASE_URL}/sensors/room1/history.json", timeout=4)
        if r.status_code == 200:
            data = r.json()
            if data and isinstance(data, dict):
                items = sorted(data.values(), key=lambda x: x.get("timestamp", ""))
                return items[-8:]  # 8 terakhir
    except:
        pass
    return []

def print_header(counter, status):
    print(f"{CYAN}{'═'*58}{RESET}")
    print(f"{CYAN}║{RESET}{BOLD}{'  🛰️  CLUBDEV IoT — SERIAL MONITOR':^56}{RESET}{CYAN}║{RESET}")
    print(f"{CYAN}║{RESET}{DIM}{'  Firebase Realtime DB  |  Pertemuan 2':^56}{RESET}{CYAN}║{RESET}")
    print(f"{CYAN}{'═'*58}{RESET}")
    print(f"  {DIM}Tick #{counter:<6}{RESET}  Interval: {INTERVAL}s  Status: {status}")
    print()

def print_sensor(data):
    suhu = float(data.get("temperature", 0))
    hum  = float(data.get("humidity", 0))
    ts   = data.get("timestamp", "N/A")
    dev  = data.get("device", "N/A")

    sc = suhu_color(suhu)
    hc = hum_color(hum)

    # Format timestamp
    try:
        dt = datetime.fromisoformat(ts)
        ts_fmt = dt.strftime("%Y-%m-%d %H:%M:%S")
    except:
        ts_fmt = ts

    print(f"  {WHITE}{'─'*54}{RESET}")
    print(f"  {BOLD}SENSOR DATA TERBARU{RESET}                    {status_suhu(suhu)}")
    print(f"  {WHITE}{'─'*54}{RESET}")
    print()
    print(f"  🌡️  Suhu      : {sc}{BOLD}{suhu:>6.1f}°C{RESET}  {draw_bar(suhu, 20, 45, 20, sc)}")
    print(f"  💧  Humidity  : {hc}{BOLD}{hum:>6.1f}%{RESET}   {draw_bar(hum, 0, 100, 20, hc)}")
    print()
    print(f"  🕐  Timestamp : {DIM}{ts_fmt}{RESET}")
    print(f"  📡  Device    : {DIM}{dev}{RESET}")
    print()

def print_history(items):
    if not items:
        print(f"  {DIM}Belum ada history.{RESET}")
        return

    print(f"  {WHITE}{'─'*54}{RESET}")
    print(f"  {BOLD}HISTORY (8 terakhir){RESET}")
    print(f"  {WHITE}{'─'*54}{RESET}")
    print(f"  {DIM}  #  Waktu       Suhu      Humidity{RESET}")

    for i, item in enumerate(reversed(items), 1):
        suhu = float(item.get("temperature", 0))
        hum  = float(item.get("humidity", 0))
        try:
            ts = datetime.fromisoformat(item.get("timestamp","")).strftime("%H:%M:%S")
        except:
            ts = "--:--:--"
        sc = suhu_color(suhu)
        hc = hum_color(hum)
        marker = f"{CYAN}▶{RESET}" if i == 1 else f"{DIM} {RESET}"
        print(f"  {marker} {DIM}{i:<2}{RESET}  {DIM}{ts}{RESET}   {sc}{suhu:>5.1f}°C{RESET}    {hc}{hum:>5.1f}%{RESET}")

def main():
    counter = 0
    print(f"{CYAN}Menghubungkan ke Firebase...{RESET}")
    time.sleep(1)

    while True:
        counter += 1
        clear()

        data = baca_data()
        history = baca_history()

        # Status badge
        if data == "CONN_ERROR":
            status = f"{RED}● CONN ERROR{RESET}"
        elif data == "TIMEOUT":
            status = f"{YELLOW}● TIMEOUT{RESET}"
        elif data == "ERROR" or data is None:
            status = f"{RED}● ERROR{RESET}"
        else:
            status = f"{GREEN}● ONLINE{RESET}"

        print_header(counter, status)

        if isinstance(data, dict):
            print_sensor(data)
        else:
            print(f"  {RED}[!] Gagal ambil data: {data}{RESET}")
            print(f"  {DIM}Cek FIREBASE_URL di baris 5.{RESET}")
            print()

        print_history(history)

        print()
        print(f"  {WHITE}{'─'*54}{RESET}")
        print(f"  {DIM}Ctrl+C untuk berhenti  |  Refresh tiap {INTERVAL} detik{RESET}")
        print(f"{CYAN}{'═'*58}{RESET}")

        time.sleep(INTERVAL)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{YELLOW}[STOP] Serial Monitor dihentikan.{RESET}\n")
