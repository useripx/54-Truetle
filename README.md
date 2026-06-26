<div align="center">

# 🐢 54 Truetle — Turtle Graphics & System Monitor

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-blue?style=for-the-badge&logo=python&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Data_Viz-11557c?style=for-the-badge&logo=plotly&logoColor=white)
![System](https://img.shields.io/badge/System-psutil-red?style=for-the-badge&logo=windows&logoColor=white)
![Repo Size](https://img.shields.io/github/repo-size/useripx/54-Truetle?style=for-the-badge&color=blue)
![Version](https://img.shields.io/badge/Version-1.0-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Selesai-brightgreen?style=for-the-badge)
![Semester](https://img.shields.io/badge/Semester-1-blueviolet?style=for-the-badge)

**Proyek eksperimental yang memuat dua aplikasi berbeda: Animasi Grafis Efek Jangka menggunakan modul `turtle`, dan Aplikasi Pemantau Performa Sistem (*System Monitor*) secara real-time berbasis GUI Tkinter.**

*Dibuat oleh Yogi Ario Pratama — NPM: 2313020004 — Proyek Semester 1*

---

</div>

## 📖 Deskripsi

**Proyek 54 (Truetle)** berisi dua skrip Python yang berdiri sendiri dengan fungsionalitas yang kontras:
1. **`main.py` (Turtle Graphics)**: Sebuah animasi grafis matematis menggunakan modul `turtle` bawaan Python. Skrip ini mensimulasikan alat jangka yang menggambar sebuah lingkaran. Dua "lengan" jangka (garis merah dan biru) bergerak secara terkoordinasi berdasarkan perhitungan sinus dan kosinus.
2. **`task.py` (System Performance Monitor)**: Sebuah aplikasi antarmuka grafis (GUI) komprehensif berbasis **Tkinter** dan **Matplotlib**. Aplikasi ini melacak dan memvisualisasikan enam metrik utama performa perangkat keras (*Hardware*) komputer secara *real-time* ke dalam 6 grafik dinamis: Penggunaan CPU, RAM, Disk, GPU, serta kecepatan jaringan Wi-Fi dan Ethernet (dalam Mbps).

## ✨ Fitur

### 🎨 Efek Jangka (main.py)
- **Mathematical Rendering** — Memanfaatkan fungsi trigonometri (`math.sin`, `math.cos`) untuk menghitung titik kordinat lengkungan lingkaran yang presisi.
- **Dual Turtle Tracking** — Menggunakan dua objek Turtle untuk menggambarkan lengan jangka yang dinamis menuju titik fokus di tengah.

### 💻 System Monitor (task.py)
- **6-in-1 Dashboard** — Menampilkan 6 *subplot* (grafik) dalam satu kanvas *figure* Matplotlib secara rapi.
- **Real-Time Data Collection** — Mengambil data spesifikasi perangkat keras setiap detik menggunakan library `psutil` dan `GPUtil`.
- **Multithreading** — Pembaruan data (*data polling*) berjalan di alur (*thread*) latar belakang yang terpisah dari *Main UI Thread* Tkinter, mencegah antarmuka grafis dari lag (pembekuan).
- **Dynamic Rescaling** — Grafik secara otomatis membuang data lama (menyimpan memori maksimal 60 detik terakhir / 1 menit) dan memperbarui batas sumbu-Y (*auto-scale*).

## 🚀 Cara Menjalankan

### Prasyarat

- **Python 3.x** terinstal.
- Instal dependensi (hanya dibutuhkan untuk `task.py`):
  ```bash
  pip install psutil gputil matplotlib numpy
  ```

### Eksekusi

Untuk menjalankan animasi lingkaran (Jangka):
```bash
python main.py
```

Untuk menjalankan Aplikasi System Monitor:
```bash
python task.py
```

## 🛠️ Teknologi

| Komponen | Detail |
|----------|--------|
| Bahasa | Python 3.x |
| GUI & Visualisasi | `tkinter`, `matplotlib`, `numpy` |
| System API | `psutil` (CPU/RAM/Net), `GPUtil` (GPU) |
| Grafis Bawaan | `turtle`, `math` |

---

## 👤 Author & Kontak

**Yogi Ario Pratama**

Jika Anda memiliki pertanyaan seputar kode ini atau ingin berdiskusi, silakan hubungi saya melalui WhatsApp:
📱 **[Chat via WhatsApp (wa.me/6281358113087)](https://wa.me/6281358113087)**

---

### 💖 Donasi

Dukungan Anda sangat berarti agar saya dapat terus semangat belajar dan mengembangkan proyek-proyek open-source lainnya. Jika berkenan memberikan donasi/apresiasi, Anda dapat menyalurkannya melalui:

💳 **Bank Seabank**

- No Rekening: **901497113744**
- Atas Nama: **Yogi Ario Pratama**

---

<div align="center">

*Proyek Mata Kuliah — Semester 1 — Teknik Informatika UNP*

</div>
