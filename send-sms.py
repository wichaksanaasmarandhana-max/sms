#!/data/data/com.termux/files/usr/bin/env python3
# send_sms.py
# Interaktif: minta nomor dan pesan lalu kirim via termux-sms-send

import subprocess
import shlex

def send_sms(number: str, message: str) -> bool:
    """
    Mengirim SMS menggunakan termux-sms-send.
    number: format tanpa prefix 'whatsapp' — contoh: +628123456789
    message: teks pesan
    """
    try:
        # -n untuk nomor tujuan; jika ingin menggunakan default, bisa hilangkan -n
        cmd = ["termux-sms-send", "-n", number, message]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0:
            print(f"[OK] Terkirim ke {number}")
            return True
        else:
            print(f"[ERR] Gagal mengirim ke {number}. rc={res.returncode}")
            print(res.stderr.strip())
            return False
    except FileNotFoundError:
        print("Perintah termux-sms-send tidak ditemukan. Pastikan Termux:API terpasang.")
        return False
    except Exception as e:
        print("Exception:", e)
        return False

def main():
    number = input("Masukkan nomor tujuan (contoh +628123...): ").strip()
    if not number:
        print("Nomor kosong. Batal.")
        return
    message = input("Masukkan pesan: ").strip()
    if not message:
        print("Pesan kosong. Batal.")
        return

    send_sms(number, message)

if __name__ == "__main__":
    main()
