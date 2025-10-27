=== BOT PANITIA RBT (Telegram + Google Drive) ===

Langkah-langkah deploy ke Render:

1️⃣ Upload semua fail (main.py + requirements.txt + README.txt) ke GitHub repo baru.

2️⃣ Pergi ke https://render.com > New Web Service > pilih repo GitHub kau.

3️⃣ Dalam bahagian konfigurasi:
   - Environment: Python 3
   - Build Command: pip install -r requirements.txt
   - Start Command: python main.py

4️⃣ (Pilihan) Tambah Environment Variable:
   - Key: BOT_TOKEN
   - Value: 8334807197:AAFxJKaUZGU1puyz206TfGx3iLvm4-ohfzs

5️⃣ Tekan "Deploy" — tunggu siap.
   Bila siap, bot akan terus online 24/7!

Ujian:
- Buka Telegram
- Cari @nama_bot_kau
- Taip: /start
  ➜ Bot akan balas link Google Drive Panitia RBT

---

Fail panitia Google Drive:
https://drive.google.com/drive/folders/12clIWH8i-PT7IhyJIO7s7qIk6UZivU_H?usp=sharing
