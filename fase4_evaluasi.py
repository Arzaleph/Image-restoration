import cv2
import numpy as np
import os
import csv

folder_root = "."
folder_gray = "1_Grayscale"
folder_hasil = "3_Filtered"
output_csv = "Laporan_Final_Lengkap.csv"

def calculate_mse(img_ref, img_test):
    if img_ref.shape != img_test.shape:
        h, w = img_test.shape[:2]
        img_ref = cv2.resize(img_ref, (w, h))
    
    err = np.sum((img_ref.astype("float") - img_test.astype("float")) ** 2)
    
    total_elements = img_ref.shape[0] * img_ref.shape[1]
    if len(img_ref.shape) == 3:
        total_elements *= img_ref.shape[2]
        
    err /= float(total_elements)
    return err

def run_final_eval():
    print("=== MULAI FASE 4: EVALUASI FINAL (64 FILE) ===")
    
    print("Loading aset referensi...")
    
    ref_land_color = cv2.imread("landscape.jpg", -1)
    ref_port_color = cv2.imread("portrait.jpg", -1)
    
    ref_land_gray = cv2.imread(os.path.join(folder_gray, "gray_landscape.jpg"), -1)
    ref_port_gray = cv2.imread(os.path.join(folder_gray, "gray_portrait.jpg"), -1)

    cek_error = False
    if ref_land_color is None:
        print("[Error] Gagal baca: landscape.jpg")
        cek_error = True
    if ref_port_color is None:
        print("[Error] Gagal baca: portrait.jpg (atau potrait.jpg?)")
        cek_error = True
    if ref_land_gray is None:
        print("[Error] Gagal baca: 1_Grayscale/gray_landscape.jpg")
        cek_error = True
    if ref_port_gray is None:
        print("[Error] Gagal baca: 1_Grayscale/gray_portrait.jpg")
        cek_error = True

    if cek_error:
        print("PROGRAM BERHENTI. Pastikan semua file aset ada di tempatnya.")
        return

    with open(output_csv, mode='w', newline='') as file_csv:
        writer = csv.writer(file_csv)
        writer.writerow(["Nama File", "Mode Gambar", "Objek", "Jenis Noise", "Filter", "Nilai MSE"])
        
        files = sorted(os.listdir(folder_hasil))
        print(f"Memeriksa {len(files)} file hasil...")

        for nama_file in files:
            if not nama_file.endswith(('.jpg', '.png')): continue
            
            if "landscape" in nama_file.lower():
                objek = "Landscape"
                is_land = True
            else:
                objek = "Portrait"
                is_land = False
            
            if "_Color_" in nama_file:
                mode = "Color"
                ref = ref_land_color if is_land else ref_port_color
            else:
                mode = "Grayscale"
                ref = ref_land_gray if is_land else ref_port_gray
            
            path_img = os.path.join(folder_hasil, nama_file)
            img_test = cv2.imread(path_img, -1)
            
            mse = calculate_mse(ref, img_test)
            
            parts = nama_file.split('_')
            nama_filter = parts[0]
            jenis_noise = parts[1] + "_" + parts[2]
            
            print(f"[{mode}] {nama_filter} on {objek} ({jenis_noise}) -> MSE: {mse:.2f}")
            writer.writerow([nama_file, mode, objek, jenis_noise, nama_filter, f"{mse:.2f}"])

    print(f"\n=== SELESAI ===Data tersimpan di: {output_csv}")

if __name__ == "__main__":
    run_final_eval()