import cv2
import numpy as np
import os
import time

folder_input = "2_Noisy"
folder_output = "3_Filtered"

if not os.path.exists(folder_output):
    os.makedirs(folder_output)

def apply_filter_2d(channel, mode='mean', window_size=3):
    h, w = channel.shape
    output = np.zeros((h, w), dtype=np.uint8)
    pad = window_size // 2
    
    padded = np.pad(channel, pad, mode='reflect')
    
    for i in range(h):
        for j in range(w):
            window = padded[i:i+window_size, j:j+window_size]
            flat = window.flatten()
            
            val = 0
            if mode == 'mean':
                val = np.mean(flat)
            elif mode == 'median':
                val = np.median(flat)
            elif mode == 'min':
                val = np.min(flat)
            elif mode == 'max':
                val = np.max(flat)
            
            output[i, j] = int(val)
    return output

def universal_filter_engine(image, mode):
    if len(image.shape) == 3: 
        b, g, r = cv2.split(image)
        
        b_clean = apply_filter_2d(b, mode)
        g_clean = apply_filter_2d(g, mode)
        r_clean = apply_filter_2d(r, mode)
        
        return cv2.merge((b_clean, g_clean, r_clean))
    
    else:
        return apply_filter_2d(image, mode)

def run_fase3():
    files = sorted(os.listdir(folder_input))
    files = [f for f in files if f.endswith(('.jpg', '.png'))]
    
    total_files = len(files)
    print(f"=== FASE 3 START: Memproses {total_files} Gambar x 4 Filter ===")
    print("Estimasi waktu: 5 - 15 menit. Jangan tutup terminal!\n")

    for idx, nama_file in enumerate(files):
        path_in = os.path.join(folder_input, nama_file)
        
        img = cv2.imread(path_in, -1)
        
        if img is None: continue
        
        print(f"[{idx+1}/{total_files}] Memproses: {nama_file} ...")
        
        filters = ['mean', 'median', 'min', 'max']
        
        for f_name in filters:
            nama_out = f"{f_name.capitalize()}_{nama_file}"
            path_out = os.path.join(folder_output, nama_out)
            
            res = universal_filter_engine(img, f_name)
            
            cv2.imwrite(path_out, res)
            
    print(f"\n=== FASE 3 SELESAI ===")
    print(f"Total 64 file tersimpan di '{folder_output}'")

if __name__ == "__main__":
    run_fase3()