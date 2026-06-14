# Pertemuan 10: Kecerdasan Buatan - Implementasi GUI untuk Penyelesaian Knapsack Problem Menggunakan Algoritma Genetika

Repositori ini dibuat untuk memenuhi tugas praktikum mata kuliah Kecerdasan Buatan (Semester 4). Fokus pada Pertemuan 10 ini adalah mengembangkan antarmuka pengguna berbasis grafis (**Graphical User Interface - GUI**) untuk mensimulasikan pencarian solusi *Knapsack Problem* menggunakan **Algoritma Genetika**.

---

## 📝 Deskripsi Tugas & Pengembangan GUI
Pada pertemuan sebelumnya, Algoritma Genetika dijalankan secara konvensional melalui terminal. Pada Pertemuan 10 ini, program ditingkatkan dengan menambahkan **GUI** agar pengguna dapat berinteraksi langsung dengan sistem evolusi secara visual dan dinamis.

### 🌟 Fitur Utama Aplikasi GUI:
* **Input Parameter Dinamis:** Pengguna dapat memasukkan parameter Algoritma Genetika secara langsung melalui *input field* (Ukuran Populasi, *Crossover Rate*, *Mutation Rate*, Kapasitas Knapsack, dan Jumlah Generasi).
* **Manajemen Data Barang:** Fitur untuk memasukkan daftar barang beserta bobot (*weight*) dan nilainya (*value*).
* **Visualisasi Proses Evolusi:** Menampilkan grafik perkembangan nilai *fitness* terbaik dari generasi ke generasi secara *real-time*.
* **Output Hasil Optimal:** Menampilkan daftar barang apa saja yang terpilih untuk dibawa, total berat akhir, serta total keuntungan maksimal yang didapatkan.

---

## 📁 Struktur Direktori
Pastikan struktur folder di komputer lokal Anda disusun sebagai berikut:

```text
📁 Pertemuan 10
    📄 algen_knapsack_gui.py   # Script Python utama aplikasi GUI Algoritma Genetika
