import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

csv_file = "Laporan_Final_Lengkap.csv"

def generate_split_charts():
    if not os.path.exists(csv_file):
        print(f"[Error] File {csv_file} tidak ditemukan!")
        return

    try:
        df = pd.read_csv(csv_file)
        df.columns = [c.strip() for c in df.columns]
    except Exception as e:
        print(f"Gagal membaca CSV: {e}")
        return

    if "Mode Gambar" in df.columns:
        col_mode = "Mode Gambar"
    elif "Mode" in df.columns:
        col_mode = "Mode"
    else:
        print("[Error] Kolom 'Mode' atau 'Mode Gambar' tidak ditemukan di CSV.")
        print("Kolom yang ada:", df.columns.tolist())
        return

    df["Label"] = df["Jenis Noise"] + " | " + df["Objek"] + " (" + df[col_mode] + ")"

    filters = ["Mean", "Median", "Min", "Max"]
    
    color_themes = {
        "Mean": "Blues_r",   
        "Median": "Oranges_r",
        "Min": "Reds_r",      
        "Max": "Greens_r"     
    }

    print("=== MULAI MEMBUAT 4 GRAFIK TERPISAH ===")

    for f in filters:
        data_f = df[df["Filter"] == f].copy()
        
        if data_f.empty:
            print(f"[Skip] Tidak ada data untuk filter {f}")
            continue

        data_f = data_f.sort_values("Nilai MSE", ascending=True)

        plt.figure(figsize=(10, 8)) 
        
        plot = sns.barplot(
            data=data_f,
            x="Nilai MSE",
            y="Label",
            palette=color_themes.get(f, "viridis")
        )

        plt.title(f"Analisis Detail: Filter {f.upper()} (MSE Terendah = Terbaik)", fontsize=14, fontweight='bold')
        plt.xlabel("Nilai Mean Squared Error (MSE)")
        plt.ylabel("Skenario Pengujian")
        plt.grid(axis='x', linestyle='--', alpha=0.5)

        for i, container in enumerate(plot.containers):
            plot.bar_label(container, fmt='%.0f', padding=3)

        plt.tight_layout()
        
        filename = f"Grafik_Filter_{f}.png"
        plt.savefig(filename)
        print(f"[Sukses] Grafik tersimpan: {filename}")
        plt.close() 

    print("\n=== SELESAI ===")

if _name_ == "_main_":
    generate_split_charts()