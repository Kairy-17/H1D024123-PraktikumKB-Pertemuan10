import random
import tkinter as tk
from tkinter import messagebox, ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

# =====================================================================
# 1. KONFIGURASI DATASET 
# =====================================================================
# Ubah nama barang, keuntungan, dan ukuran sesuai instruksi asisten/dosen Anda
barang = [
    ("Barang1", 20, 10),
    ("Barang2", 40, 20),
    ("Barang3", 50, 30),
    ("Barang4", 30, 15),
    ("Barang5", 60, 25)
]
kapasitas_maksimal = 50  # Sesuaikan ukuran maksimal gudang/tas

# Parameter GA Standar
ukuran_populasi = 50
probabilitas_crossover = 0.8
probabilitas_mutasi = 0.1
jumlah_generasi = 100

# =====================================================================
# 2. FUNGSI OPERATOR ALGORITMA GENETIKA (KUMPULAN METODE)
# =====================================================================

def hitung_fitness(individu):
    total_untung = 0
    total_ukuran = 0
    for i in range(len(individu)):
        if individu[i] == 1:
            total_untung += barang[i][1]
            total_ukuran += barang[i][2]
    if total_ukuran > kapasitas_maksimal:
        return 0
    return total_untung

# --- METODE SELEKSI ---
def seleksi_rws(populasi, nilai_fitness):
    """Roulette Wheel Selection"""
    total_fitness = sum(nilai_fitness)
    if total_fitness == 0:
        return random.choice(populasi)
    titik_panah = random.uniform(0, total_fitness)
    kumulatif = 0
    for i in range(len(populasi)):
        kumulatif += nilai_fitness[i]
        if kumulatif >= titik_panah:
            return populasi[i]
    return populasi[-1]

def seleksi_ts(populasi, nilai_fitness, k=3):
    """Tournament Selection"""
    terpilih = random.sample(list(zip(populasi, nilai_fitness)), k)
    terpilih.sort(key=lambda x: x[1], reverse=True)
    return terpilih[0][0]

# --- METODE CROSSOVER ---
def crossover_one_point(ortu1, ortu2):
    titik = random.randint(1, len(ortu1) - 1)
    return ortu1[:titik] + ortu2[titik:], ortu2[:titik] + ortu1[titik:]

def crossover_two_point(ortu1, ortu2):
    if len(ortu1) < 3:
        return crossover_one_point(ortu1, ortu2)
    titik1 = random.randint(1, len(ortu1) - 2)
    titik2 = random.randint(titik1 + 1, len(ortu1) - 1)
    anak1 = ortu1[:titik1] + ortu2[titik1:titik2] + ortu1[titik2:]
    anak2 = ortu2[:titik1] + ortu1[titik1:titik2] + ortu2[titik2:]
    return anak1, anak2

def crossover_uniform(ortu1, ortu2):
    anak1, anak2 = [], []
    for g1, g2 in zip(ortu1, ortu2):
        if random.random() < 0.5:
            anak1.append(g1)
            anak2.append(g2)
        else:
            anak1.append(g2)
            anak2.append(g1)
    return anak1, anak2

# --- METODE MUTASI ---
def mutasi_flip(individu, p_mutasi):
    """Flip Bit Mutation"""
    for i in range(len(individu)):
        if random.random() < p_mutasi:
            individu[i] = 1 - individu[i]
    return individu

def mutasi_swap(individu, p_mutasi):
    """Swap Mutation"""
    if random.random() < p_mutasi and len(individu) > 1:
        idx1, idx2 = random.sample(range(len(individu)), 2)
        individu[idx1], individu[idx2] = individu[idx2], idx1
    return individu


# =====================================================================
# 3. LOGIKA JALANNYA EVOLUSI (ENGINE)
# =====================================================================

def jalankan_algoritma(metode_seleksi, metode_crossover, metode_mutasi):
    jumlah_gen = len(barang)
    populasi = [[random.randint(0, 1) for _ in range(jumlah_gen)] for _ in range(ukuran_populasi)]
    
    riwayat_terbaik = []
    riwayat_rata_rata = []
    
    for gen in range(jumlah_generasi):
        nilai_fitness = [hitung_fitness(ind) for ind in populasi]
        
        riwayat_terbaik.append(max(nilai_fitness))
        riwayat_rata_rata.append(np.mean(nilai_fitness))
        
        populasi_baru = []
        while len(populasi_baru) < ukuran_populasi:
            # 1. Jalankan Seleksi Orang Tua
            if metode_seleksi == "RWS":
                ortu1 = seleksi_rws(populasi, nilai_fitness)
                ortu2 = seleksi_rws(populasi, nilai_fitness)
            else:  # TS
                ortu1 = seleksi_ts(populasi, nilai_fitness)
                ortu2 = seleksi_ts(populasi, nilai_fitness)
                
            # 2. Jalankan Crossover
            if random.random() < probabilitas_crossover:
                if metode_crossover == "One Point":
                    anak1, anak2 = crossover_one_point(ortu1, ortu2)
                elif metode_crossover == "Two Point":
                    anak1, anak2 = crossover_two_point(ortu1, ortu2)
                else:  # Uniform
                    anak1, anak2 = crossover_uniform(ortu1, ortu2)
            else:
                anak1, anak2 = ortu1.copy(), ortu2.copy()
                
            # 3. Jalankan Mutasi
            if metode_mutasi == "Flip":
                anak1 = mutasi_flip(anak1, probabilitas_mutasi)
                anak2 = mutasi_flip(anak2, probabilitas_mutasi)
            else:  # Swap
                anak1 = mutasi_swap(anak1, probabilitas_mutasi)
                anak2 = mutasi_swap(anak2, probabilitas_mutasi)
                
            populasi_baru.append(anak1)
            if len(populasi_baru) < ukuran_populasi:
                populasi_baru.append(anak2)
                
        populasi = populasi_baru
        
    fitness_akhir = [hitung_fitness(ind) for ind in populasi]
    best_ind = populasi[np.argmax(fitness_akhir)]
    return best_ind, riwayat_terbaik, riwayat_rata_rata


# =====================================================================
# 4. ANTARMUKA / TAMPILAN GUI (TKINTER)
# =====================================================================

class AppGA:
    def __init__(self, root):
        self.root = root
        self.root.title("Praktikum Algen 2 - Knapsack Problem")
        self.root.geometry("900x650")
        
        # --- Frame Atas (Pengaturan Metode Berdasarkan NIM) ---
        frame_opsi = tk.LabelFrame(root, text=" Pengaturan Metode Sesuai Aturan NIM ", padx=15, pady=10)
        frame_opsi.pack(fill="x", padx=15, pady=10)
        
        tk.Label(frame_opsi, text="Metode Seleksi:").grid(row=0, column=0, sticky="w", pady=5)
        self.combo_seleksi = ttk.Combobox(frame_opsi, values=["RWS", "TS"], state="readonly", width=15)
        self.combo_seleksi.set("RWS")  # Default awal
        self.combo_seleksi.grid(row=0, column=1, padx=10)
        
        tk.Label(frame_opsi, text="Metode Crossover:").grid(row=0, column=2, sticky="w", pady=5)
        self.combo_cross = ttk.Combobox(frame_opsi, values=["One Point", "Two Point", "Uniform"], state="readonly", width=15)
        self.combo_cross.set("One Point")
        self.combo_cross.grid(row=0, column=3, padx=10)
        
        tk.Label(frame_opsi, text="Metode Mutasi:").grid(row=0, column=4, sticky="w", pady=5)
        self.combo_mutasi = ttk.Combobox(frame_opsi, values=["Flip", "Swap"], state="readonly", width=15)
        self.combo_mutasi.set("Flip")
        self.combo_mutasi.grid(row=0, column=5, padx=10)
        
        btn_hitung = tk.Button(frame_opsi, text="PROSES EVOLUSI", command=self.proses, bg="#27ae60", fg="white", font=("Arial", 10, "bold"), padx=10)
        btn_hitung.grid(row=0, column=6, padx=20)
        
        # --- Frame Bawah (Kiri: Output Teks, Kanan: Grafik) ---
        self.frame_konten = tk.Frame(root)
        self.frame_konten.pack(fill="both", expand=True, padx=15, pady=5)
        
        # Output Teks Hasil
        self.txt_hasil = tk.Text(self.frame_konten, width=35, font=("Courier New", 10), bd=2, relief="groove")
        self.txt_hasil.pack(side="left", fill="y", padx=(0, 10))
        self.txt_hasil.insert("1.0", "Silakan atur metode\nlalu klik tombol\nPROSES EVOLUSI.")
        
        # Area Grafik Canvas Matplotlib
        self.fig, self.ax = plt.subplots(figsize=(5, 4), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.frame_konten)
        self.canvas.get_tk_widget().pack(side="right", fill="both", expand=True)

    def proses(self):
        sel = self.combo_seleksi.get()
        cross = self.combo_cross.get()
        mut = self.combo_mutasi.get()
        
        # Jalankan GA Engine
        best_kromosom, h_terbaik, h_rata = jalankan_algoritma(sel, cross, mut)
        
        # Hitung Barang Terpilih
        barang_pilihan = []
        total_untung = 0
        total_ukuran = 0
        for i in range(len(best_kromosom)):
            if best_kromosom[i] == 1:
                barang_pilihan.append(barang[i][0])
                total_untung += barang[i][1]
                total_ukuran += barang[i][2]
                
        # Cetak Hasil ke Komponen GUI Text
        self.txt_hasil.delete("1.0", tk.END)
        self.txt_hasil.insert(tk.END, "=== HASIL OPTIMASI ===\n\n")
        self.txt_hasil.insert(tk.END, f"Seleksi   : {sel}\n")
        self.txt_hasil.insert(tk.END, f"Crossover : {cross}\n")
        self.txt_hasil.insert(tk.END, f"Mutasi    : {mut}\n\n")
        self.txt_hasil.insert(tk.END, f"Fitness Terbaik: {total_untung}\n")
        self.txt_hasil.insert(tk.END, f"Total Ukuran   : {total_ukuran}/{kapasitas_maksimal}\n\n")
        self.txt_hasil.insert(tk.END, "Barang Yang Dibeli:\n")
        for b in barang_pilihan:
            self.txt_hasil.insert(tk.END, f" - {b}\n")
            
        # Update Visualisasi Grafik pada Canvas GUI
        self.ax.clear()
        self.ax.plot(h_terbaik, color="blue", label="Fitness Tertinggi")
        self.ax.plot(h_rata, color="red", label="Rerata Fitness")
        self.ax.set_title("Grafik Kinerja Performa GA")
        self.ax.set_xlabel("Generasi")
        self.ax.set_ylabel("Nilai Fitness")
        self.ax.legend()
        self.ax.grid(True, linestyle="--", alpha=0.6)
        self.canvas.draw()

if __name__ == "__main__":
    root = tk.Tk()
    app = AppGA(root)
    root.mainloop()